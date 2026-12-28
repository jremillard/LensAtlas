# Materials

Index `n` and absorption `k` by wavelength in nm, 350 to 1200 nm in steps of 5 nm. Interpolate linearly.
[materials.json](materials.json) has the facts below for programs.
A name such as `TiO2-2.30-at-688` means: the measured index, multiplied by a constant so that it is 2.30 at
688 nm, the value a source prints. The absorption is not changed.

The data come from [refractiveindex.info](https://refractiveindex.info) by Mikhail Polyanskiy, which is in the public domain (CC0),
version e6d15e3 of 2026-11-06. N-BK7 is calculated from the constants in the Schott data sheet.

| file | what | multiplied by | measured by |
|---|---|---|---|
| Ag | silver film, protected and annealed |  | Jiang, Pillai and Green, Sci. Rep. 6, 30605 (2016) |
| Al | evaporated aluminum |  | Rakić, Appl. Opt. 34, 4755 (1995) |
| Al2O3 | aluminum oxide film, evaporated |  | Franta and others, Proc. SPIE 9628, 96281U (2015) |
| Al2O3-1.65-at-550 | aluminum oxide film, evaporated | 0.9963 | Franta and others, Proc. SPIE 9628, 96281U (2015) |
| Al2O3-1.654-at-780 | aluminum oxide film, evaporated | 1.0047 | Franta and others, Proc. SPIE 9628, 96281U (2015) |
| MgF2-1.38-at-587.6 | magnesium fluoride crystal, ordinary ray | 1.0016 | Dodge, Appl. Opt. 23, 1980 (1984) |
| MgF2-1.39-at-550 | magnesium fluoride crystal, ordinary ray | 1.0083 | Dodge, Appl. Opt. 23, 1980 (1984) |
| MgF2-SiO2-1.26-at-550 | magnesium fluoride crystal, ordinary ray, scaled down for the porous layer | 0.9140 | Dodge, Appl. Opt. 23, 1980 (1984) |
| SiO2 | fused silica |  | Malitson, J. Opt. Soc. Am. 55, 1205 (1965) |
| SiO2-1.454-at-780 | fused silica | 1.0002 | Malitson, J. Opt. Soc. Am. 55, 1205 (1965) |
| SiO2-1.46-at-688 | fused silica | 1.0030 | Malitson, J. Opt. Soc. Am. 55, 1205 (1965) |
| TiO2 | titanium dioxide film, evaporated |  | Franta and others, Proc. SPIE 9628, 96281U (2015) |
| TiO2-2.30-at-688 | titanium dioxide film, evaporated | 1.0061 | Franta and others, Proc. SPIE 9628, 96281U (2015) |
| TiO2-2.316-at-780 | titanium dioxide film, evaporated | 1.0227 | Franta and others, Proc. SPIE 9628, 96281U (2015) |
| TiO2-2.443-at-380 | titanium dioxide film, evaporated | 0.9225 | Franta and others, Proc. SPIE 9628, 96281U (2015) |
| ZrO2-TiO2-2.12-at-550 | titanium dioxide film, evaporated, scaled down for the mixture | 0.9035 | Franta and others, Proc. SPIE 9628, 96281U (2015) |
| N-BK7 | crown glass |  | Schott data sheet |
