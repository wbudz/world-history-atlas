# Key information
When: 50 000 - 20 000 BP
What: Later Stone Age in Africa, Upper Paleolithic in Eurasia
Where: Africa, Eurasia, Australia   
Type: prehistoric
Scale: 1:45 000 000 (A3 landscape)

# Introduction
During this period, most of the world was in the Upper (Late) Paleolithic, while in Africa the equivalent was early part of Later Stone Age. This era was characterized by more sophisticated stone-tool technologies and the widespread control of fire, including the ability to light and maintain it when needed. This expanded the limits of human habitation, allowing remote regions such as northern Siberia to be occupied during this period.
The ability to start fires and to wear sewn clothing made from animal hides was especially important as temperatures fell. The Last Glacial Maximum reached its greatest extent around 26,000-20,000 BP and meant that average temperatures were about 6°C lower than they are today [^last_glacial_maximum]. This caused vast areas of Eurasia and North America to be covered by ice sheets, including regions that are temperate today.
The glacial period also lowered sea levels because water was trapped in ice; average sea levels fell by roughly 125 meters below present levels. This facilitated migration because extensive portions of the continental shelves emerged as low-lying plains. These included the Doggerland, which helped populations reach Britain; parts of the Indonesian archipelago and Sahul, which helped humans reach Australia; and, most importantly, the land bridge across the present-day Bering Strait. This likely enabled humans, already adapted to cold conditions, to move from Chukotka to Alaska and, after the Laurentide Ice Sheet began to retreat, into the rest of the Americas [^early_human_migrations].
This period is also notable for early art, which reflects the development of human cognitive abilities and suggests that some societies had enough time and resources to pursue non-essential activities. The earliest art generally took the form of figurines and cave art. Female figurines, collectively known as Venuses, along with painted hand stencils and animal imagery, are among the defining artistic forms of the period [^prehistoric_art].

# Notes
* The map presents approximate shapes of landmasses around 20 000 BP (end of presented time period), in major part due to importance of land bridges for human migrations. Landmasses were generated based on current isoline of 120 meters below sea level, with manual adjustments where needed.
* The dates marking the Upper Paleolithic and Later Stone Age are approximate and may vary by region; end of the included period coincides with the beginning of Mesolithic period in Middle East; Paleolithic period took longer to end in other parts of the world.
* "Venus" is a customary designation of female figurines produced during Upper Paleolithic period, derived from Roman goddess associated with love and beauty. Statuettes might have been associated with fertility rites but this interpretation is difficult to prove and debated.

# Sources
Vector and raster Earth data: Made with Natural Earth. Free vector and raster map data @ naturalearthdata.com.
Icons by SVG Repo (https://www.svgrepo.com).
Sources for data polygons and points listed in the source QGZ file.

Shape of continents: own work based on The GEBCO Grid: GEBCO Bathymetric Compilation Group 2026 (2026). The GEBCO_2026 Grid - a continuous terrain model for oceans and land at 15 arc-second intervals. doi:10.5285/4f68d5c7-45eb-f999-e063-7086abc036fa, Link: https://doi.org/10.5285/4f68d5c7-45eb-f999-e063-7086abc036fa; using source raster image GEBCO_2026_sub_ice, with 120 meters below current sea level used as approximate border of landmasses (using QGIS Raster Calculator with "GEBCO_2026_sub_ice@1>=-120" expression). Resulting raster image sieved with 1000 threshold (QGIS GDAL Sieve) and polygonized to vector (QGIS Polygonize Raster to Vector). Layer then reprojected to World Robinson (QGIS Reproject layer), simplified with 1 kilometer tolerance (QGIS Simplify), and then parts with areas less that 1000 km2 were removed (QGIS Remove parts by area). The resulting landmass vector data was merged with current continental data (so that new land is only added on top of current and nothing is removed).

Additionally:
* North American ice caps under Creative Commons Attribution 4.0 International: Dalton, A. S., Dulfer, H. E., Margold, M., Heyman, J., Clague, J. J., Froese, D. G., Gauthier, M. S., Hughes, A. L. C., Jennings, C. E., Norris, S. L., & Stoker, B. J. (2023). North American Deglacial Isochrones, version 1 (NADI-1) [Dataset]. In Quaternary Science Reviews (Vol. 321, p. 108345). Quaternary Science Reviews DOI: 10.1016/j.quascirev.2023.108345. https://doi.org/10.5281/zenodo.8161764
* Eurasian ice caps under Creative Commons Attribution 3.0 Unported (CC-BY-3.0): Hughes, Anna L C; Gyllencreutz, Richard; Lohne, Øystein S; Mangerud, Jan; Svendsen, John Inge (2015): DATED-1: compilation of dates and time-slice reconstruction of the build-up and retreat of the last Eurasian (British-Irish, Scandinavian, Svalbard-Barents-Kara Seas) Ice Sheets 40-10 ka [dataset]. Department of Earth Science, University of Bergen and Bjerknes Centre for Climate Research, PANGAEA, https://doi.org/10.1594/PANGAEA.848117

Extra information:
* The lion man from the Stadel Cave in Hohlenstein, Lonetal. Author: Dagmar Hollmann / Wikimedia Commons, License: CC BY-SA 4.0. https://en.wikipedia.org/wiki/Lion-man_of_Hohlenstein-Stadel#/media/File:Loewenmensch1.jpg
* Venus of Hohle Fels, the earliest known Venus figurine. Cátedra de Cultura Científica de la UPV/EHU, License: CC BY-NC-ND 4.0. https://mujeresconciencia.com/2015/08/31/en-tiempos-paleoliticos-el-significativo-florecer-de-la-imagen-femenina/
* Replica of paintings in the Chauvet Cave. Author: HTO - Self-photographed, Public Domain, https://commons.wikimedia.org/w/index.php?curid=6909222
* Venus of Dolní Věstonice. Author: Petr Novák, Wikipedia, License: Creative Commons Attribution-Share Alike 2.5 Generic, https://en.wikipedia.org/wiki/File:Vestonicka_venuse_edit.jpg 
* Female face, ivory carving, Dolní Věstonice, Gravettian, 28 000 - 22 000 BP. Author: Zde. License: Creative Commons Attribution-Share Alike 4.0 International, https://en.wikipedia.org/wiki/File:Female_face,_ivory_carving,_Doln%C3%AD_V%C4%9Bstonice,_Gravettian,_28_000_-_22_000_BP.jpg
* Apollo 11 stones. Author: Jonathan Keck. License: Creative Commons Attribution-ShareAlike 4.0 International License. https://www.jonathandkeck.com/image-1-apollo-11-stones/
* Venus of Willendorf. Author: Bjørn Christian Tørrissen, https://bjornfree.com/travel/galleries/. License: Creative Commons Attribution-Share Alike 4.0 International. https://commons.wikimedia.org/wiki/File:Venus_of_Willendorf_-_All_sides.jpg
* Sulawesi warty pig. Author: Rosa Rubicondior. License: Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License. https://rosarubicondior.blogspot.com/2021/01/bad-news-for-creationists-rock-painting.html

# Further reading
* https://en.wikipedia.org/wiki/Upper_Paleolithic

# Changelog
2026-11-29: initial version
2026-12-01: fixed BCE -> BP dating

[^last_glacial_maximum]: https://en.wikipedia.org/wiki/Last_Glacial_Maximum
[^early_human_migrations]: https://en.wikipedia.org/wiki/Early_human_migrations
[^prehistoric_art]: https://en.wikipedia.org/wiki/Prehistoric_art