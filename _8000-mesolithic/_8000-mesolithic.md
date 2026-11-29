# Key information
When: 18 000 - 8000 BCE
What: Late Upper Paleolithic and Early Mesolithic in Eurasia, Later Stone Age in Africa
Where: Africa, Eurasia, Australia
Type: prehistoric
Scale: 1:45 000 000 (A3 landscape)

# Introduction
The period was shaped by the end of Last Glacial Maximum. Warming underwent reversal in pars of the Northern Hemisphere during Younger Dryas [^younger_dryas], the period as a whole resulted in subsequent deglaciation. Previous formed bridges did not disappear overnight but shape of landmasses gradually aligned closer to current one. Rising seas submerged low-lying plains and land connections, while retreating ice and changing environments altered where people could live and travel. Climate became milder and eased habitation of northern lands. More complex food practices had time to develop, broadening human diet and improving chance of survival. Locally, in most fertile areas, it allowed humans to gather wild cereals. Neolithic Revolution was however yet to happen.
There was no breakthrough comparable with adoption of agriculture and wide domestication of animals but the period had a few breakthroughs that underlined slow maturing of human civilization in that time. There are traces of temporary settlements, with huts built from different materials, usually indirectly identified as wood, turf, hide, thatch, and bones. Some of the earliest known pottery vessels come from Xianren Cave in modern China, dated to around 18-17 thousand years BC; pottery appeared before farming in parts of East Asia. While difficult to pinpoint time when dogs were broadly domesticated, this predated agriculture and may have happened during the period[^domestication_of_dog].
Apart from this, humans improved previous toolmaking techniques, and Mesolithic period is marked by several technocomplexes producing different varieties of more specialized stone tools, including microliths in some regions[^microliths]. Art, burial, fishing, and the use of bone and antler tools continued as well but this was highly dependent on specific time and place.

# Notes
* The map presents approximate shapes of landmasses around 8000 BCE (end of presented time period). Landmasses were generated based on current isoline of 25 meters below sea level, with manual adjustments where needed.
* The dates marking Mesolithic (or Epipaleolithic) period are approximate and may vary by region; the idea was to present part of the period that is commonly described as such in major parts of Eurasia and Africa, ending at the point when transition into Neolithic takes place in the Middle East.
* The map includes Pre-Pottery Neolithic technocomplex and related archeological sites, relevant to end of the presented period, but otherwise does not focus on earliest phase of Neolithic shift in Fertile Crescent.

# Sources
Vector and raster Earth data: Made with Natural Earth. Free vector and raster map data @ naturalearthdata.com.
Icons by SVG Repo (https://www.svgrepo.com).
Sources for data polygons and points listed in the source QGZ file.
Shape of continents: own work based on The GEBCO Grid: GEBCO Bathymetric Compilation Group 2026 (2026). The GEBCO_2026 Grid - a continuous terrain model for oceans and land at 15 arc-second intervals. doi:10.5285/4f68d5c7-45eb-f999-e063-7086abc036fa, Link: https://doi.org/10.5285/4f68d5c7-45eb-f999-e063-7086abc036fa; using source raster image GEBCO_2026_sub_ice, with 25 meters below current sea level used as approximate border of landmasses (using QGIS Raster Calculator with "GEBCO_2026_sub_ice@1>=-25" expression). Resulting raster image sieved with 1000 threshold (QGIS GDAL Sieve) and polygonized to vector (QGIS Polygonize Raster to Vector). Layer then reprojected to World Robinson (QGIS Reproject layer), simplified with 1 kilometer tolerance (QGIS Simplify), and then parts with areas less that 1000 km2 were removed (QGIS Remove parts by area). The resulting landmass vector data was merged with current continental data (so that new land is only added on top of current and nothing is removed).

Additionally:
* Areas of human habitation partially after: Prehistory Atlas https://indo-european.eu/maps/, licensed under Creative Commons Attribution 3.0 Unported License.
* Ancient North Eurasians dispersion according to: https://en.wikipedia.org/wiki/Ancient_North_Eurasian#/media/File:ANE_dispertion.jpg.

# Further reading
* https://en.wikipedia.org/wiki/Mesolithic

[^younger_dryas]: https://en.wikipedia.org/wiki/Younger_Dryas
[^domestication_of_dog]: https://en.wikipedia.org/wiki/Domestication_of_the_dog
[^microliths]: https://en.wikipedia.org/wiki/Microlith