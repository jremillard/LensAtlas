# Lithography lens, 193 nm, 4:1, NA 0.85

- lens: US7714307B2/table-3
- source: US7714307B2
- example: Tables 3 to 5, Fig. 18, in text.md
- type: lithography, lenses
- elements: 41
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.85
- wavelength_um: 0.193368
- reading: AI

## Description

A dry lithography lens of fused silica for 193 nm by ASML, from the patent "Method of designing a
projection system, lithographic apparatus and device manufacturing method". The patent finds new
lens shapes in a systematic way, by putting thin lenses into known ones ("saddle points").

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 193.368 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1.
- Stop: surface 27.
- Aperture: numerical aperture 0.85. It is printed for the side of the image.
- Field: image heights up to 14.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 898.0238596546 | 11.4782608731 | 1.560786 | asphere |
| 2 | 134.4639377605 | 9.481780512 | 1.000300 |  |
| 3 | 279.5895109667 | 12.1628486499 | 1.560786 | asphere |
| 4 | 429.7133867438 | 30.5763283345 | 1.000300 |  |
| 5 | -133.5758283049 | 52.2609104477 | 1.560786 |  |
| 6 | -168.2294981089 | 1 | 1.000300 |  |
| 7 | -322.6544244336 | 52.1915639063 | 1.560786 |  |
| 8 | -332.142084552 | 1 | 1.000300 |  |
| 9 | 487.5366908432 | 53.4932785237 | 1.560786 |  |
| 10 | -336.5951246576 | 8.8328211899 | 1.000300 |  |
| 11 | 208.1966784658 | 55.9584509243 | 1.560786 |  |
| 12 | -2623.4975084319 | 1 | 1.000300 |  |
| 13 | 193.3076181112 | 52 | 1.560786 |  |
| 14 | 155.9683349437 | 32.9455980804 | 1.000300 |  |
| 15 | -12881.3575310104 | 12.5915495035 | 1.560786 |  |
| 16 | 403.3699366342 | 38.7100608856 | 1.000300 | asphere |
| 17 | -105.7488591094 | 5.6584620348 | 1.560786 |  |
| 18 | 167.8815054456 | 26.2063087045 | 1.000300 |  |
| 19 | -163.0859718377 | 43.3797347636 | 1.560786 |  |
| 20 | -217.1366872245 | 7.7534825674 | 1.000300 |  |
| 21 | -797.7226568728 | 21.7839396346 | 1.560786 | asphere |
| 22 | 207.5826873419 | 28.5496395352 | 1.000300 |  |
| 23 | -1088.158292285 | 36.4121314285 | 1.560786 |  |
| 24 | -181.2554829261 | 2.8734078674 | 1.000300 |  |
| 25 | 298.7822089781 | 31.8456070276 | 1.560786 |  |
| 26 | 1037.5451448523 | 35.3190829377 | 1.000300 | asphere |
| 27 | infinity | 7.6728841288 | 1.000300 | aperture stop |
| 28 | 403.1950035174 | 54.0542249345 | 1.560786 |  |
| 29 | -3049.0001856327 | 26.0031544427 | 1.000300 | asphere |
| 30 | 1664.907252749 | 48.7708456771 | 1.560786 |  |
| 31 | -306.6600405659 | 0.334832322 | 1.000300 |  |
| 32 | 188.8398280698 | 46.8455217041 | 1.560786 |  |
| 33 | 208.1170047015 | 2.4081541896 | 1.000300 |  |
| 34 | 135.1326284397 | 46.3838349983 | 1.560786 |  |
| 35 | 396.1033936933 | 1 | 1.000300 |  |
| 36 | 116.1878210795 | 47.8154003025 | 1.560786 |  |
| 37 | 201.5893705614 | 9.0018708281 | 1.000300 |  |
| 38 | 536.4315652309 | 36.6317358331 | 1.560786 | asphere |
| 39 | 820.2486619063 | 3.2082620695 | 1.000300 |  |
| 40 | infinity | 10 | 1.560786 |  |
| 41 | infinity | 8 | 1.000302 |  |

Materials are given by index: fused silica, and gas of 1.0003 between the lenses.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.827356401E-07 | -1.964723247E-11 | 2.826932271E-15 | -3.74016622E-19 | 3.076574013E-23 | -1.219964317E-28 | -2.296232868E-31 |
| 3 | 0 | 8.134674858E-08 | 1.104556698E-11 | -1.685618766E-15 | 1.87988583E-19 | -1.023459956E-23 | -4.912925606E-28 | 1.749013548E-31 |
| 16 | 0 | 7.319068222E-08 | 2.110164496E-12 | -1.231572849E-16 | 1.11183883E-19 | -4.827860977E-23 | 1.002154882E-26 | -1.01092507E-30 |
| 21 | 0 | 5.184566313E-08 | 2.219202716E-12 | 4.794557685E-17 | -2.37716357E-21 | 5.789862375E-26 | -5.785892172E-29 | 3.675508546E-33 |
| 26 | 0 | 1.322829666E-08 | -2.359107509E-13 | -7.41873124E-18 | 6.10788293E-23 | -6.637329327E-27 | 5.771574474E-31 | -1.659844755E-35 |
| 29 | 0 | 5.200370613E-09 | 3.266751776E-13 | 3.648281997E-18 | -8.12903873E-23 | 7.955327013E-27 | -3.788219518E-31 | 7.724948872E-36 |
| 38 | 0 | -9.269356549E-08 | 2.721883131E-12 | 9.611406529E-16 | -3.52824389E-20 | -2.306888008E-23 | 3.782079247E-27 | -2.077933409E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.25 |  | 0.0003 | printed | Table 5 |
| bf | paraxial image distance from the last surface |  | 8 | mm | 0.004 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers of the surfaces are one less than in the patent: its surface 1, a plane at a distance
  of zero from the next one, is left out.
- The light on the axis meets within 0.01 waves at full aperture; the patent prints an rms of 0.0008
  waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.85 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
