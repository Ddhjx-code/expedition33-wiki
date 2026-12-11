import { MetadataRoute } from "next";
import { getAllSlugs, getPageContent } from "@/lib/content";

const BASE_URL = "https://expedition33.wiki";

// A page with no lastUpdated gets no lastModified at all rather than "now":
// the build timestamp changes on every deploy and teaches crawlers to ignore
// the field. The home page (which has no source date) inherits the newest
// content date for the same reason.
export default function sitemap(): MetadataRoute.Sitemap {
  let latest = 0;

  const contentPages: MetadataRoute.Sitemap = getAllSlugs().map((slug) => {
    const content = getPageContent(slug);
    const updated = content?.lastUpdated ? new Date(content.lastUpdated) : undefined;
    const valid = updated && !Number.isNaN(updated.getTime()) ? updated : undefined;
    if (valid && valid.getTime() > latest) latest = valid.getTime();
    return {
      url: `${BASE_URL}/${slug}`,
      lastModified: valid,
      changeFrequency: "weekly" as const,
      priority: 0.8,
    };
  });

  return [
    {
      url: BASE_URL,
      lastModified: latest ? new Date(latest) : undefined,
      changeFrequency: "daily",
      priority: 1.0,
    },
    ...contentPages,
  ];
}
