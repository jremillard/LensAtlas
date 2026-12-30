# Lithography lens for the mercury i line, NA 0.65, one aspheric surface

- lens: US6806942B2/table-6
- source: US6806942B2
- example: Table 6, FIG. 7, in text.md
- type: lithography, lenses
- elements: 31
- surfaces: sphere, even asphere
- materials: FK5, fused silica, LLF1, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.65
- wavelength_um: 0.3655
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. It works with the light
of a mercury lamp at 365.5 nm and is corrected for a wide band around it. The beam has three wide
and two narrow places. 30 lenses and a flat plate. The glasses near the wafer are ones that do not
get darker in strong ultraviolet light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 365.5 nm, the wavelength of the patent: FK5 1.50393369, SiO2 1.47449062 and LLF1
  1.57916392. The gas between the lenses has an index of its own in the table: L710 0.999982, HE22
  0.999756.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium L710.
- Stop: surface 44.
- Numerical aperture at the object 0.1625.
- Field: object heights up to 54.41.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.509726858 | L710 |  |
| 2 | -345.837608233 | 20.937634434 | FK5 |  |
| 3 | -138.710240702 | 4.139495305 | HE22 |  |
| 4 | -117.590857172 | 7 | FK5 |  |
| 5 | -231.054862836 | 0.7 | HE22 |  |
| 6 | -579.679241805 | 28.686881101 | FK5 |  |
| 7 | -137.166922545 | 0.7 | HE22 |  |
| 8 | 120.364915645 | 24.197329481 | FK5 |  |
| 9 | 1050.735539941 | 0.7 | HE22 |  |
| 10 | 199.473249572 | 7 | FK5 |  |
| 11 | 100.241943039 | 11.872055781 | HE22 |  |
| 12 | 220.743162395 | 7 | FK5 |  |
| 13 | 109.954107613 | 20.291682547 | HE22 |  |
| 14 | -366.690835026 | 7 | FK5 |  |
| 15 | 168.903118236 | 22.511779576 | HE22 |  |
| 16 | -139.218031623 | 8.985080714 | FK5 |  |
| 17 | -123.5674 | 2.5 | HE22 |  |
| 18 | -128.783147634 | 13.174515048 | FK5 |  |
| 19 | 277.363638285 | 16.146941688 | HE22 |  |
| 20 | -374.603552926 | 11.576860915 | SiO2 |  |
| 21 | -343.08973 | 0.711044489 | HE22 | asphere |
| 22 | -420.199838469 | 18.542914675 | FK5 |  |
| 23 | -155.539539836 | 17.496701961 | HE22 |  |
| 24 | 1333.80909329 | 36.124714972 | FK5 |  |
| 25 | -185.832172282 | 0.7 | HE22 |  |
| 26 | 250.721900038 | 41.103381343 | FK5 |  |
| 27 | -332.445610329 | 0.7 | HE22 |  |
| 28 | 116.444713685 | 47.036743919 | FK5 |  |
| 29 | 111.619277578 | 16.476537641 | HE22 |  |
| 30 | 447.447071546 | 7.025570125 | LLF1 |  |
| 31 | 129.972246168 | 6.762847605 | HE22 |  |
| 32 | 209.060715792 | 6 | LLF1 |  |
| 33 | 142.896213121 | 23.909037803 | HE22 |  |
| 34 | -143.341221627 | 6 | LLF1 |  |
| 35 | 229.232144802 | 26.400382259 | HE22 |  |
| 36 | -102.036060134 | 6.945363072 | LLF1 |  |
| 37 | 657.537737065 | 12.681324161 | HE22 |  |
| 38 | -530.143894386 | 27.703305073 | FK5 |  |
| 39 | -159.801566428 | 0.7 | HE22 |  |
| 40 | 765.615799963 | 32.449421705 | FK5 |  |
| 41 | -230.21950074 | 25.661035204 | HE22 |  |
| 42 | -2006.326386923 | 23.268749957 | FK5 |  |
| 43 | -281.880872075 | 7 | HE22 |  |
| 44 | infinity | 0 | HE22 | diaphragm |
| 45 | 812.988201022 | 25.496187393 | FK5 |  |
| 46 | -483.887830132 | 0.7 | HE22 |  |
| 47 | 409.386219611 | 30.113836534 | FK5 |  |
| 48 | -620.224929129 | 13.212599489 | HE22 |  |
| 49 | -277.990919522 | 10 | LLF1 |  |
| 50 | 264.328541579 | 10.759380926 | HE22 |  |
| 51 | 259.384813207 | 56.002902356 | FK5 |  |
| 52 | -293.158581481 | 0.7 | HE22 |  |
| 53 | 187.83497474 | 29.248655554 | FK5 |  |
| 54 | 817.29335984 | 0.7 | HE22 |  |
| 55 | 147.554780891 | 37.816848863 | FK5 |  |
| 56 | -1882.512255332 | 4.274618665 | HE22 |  |
| 57 | -689.15532267 | 8.806734917 | LLF1 |  |
| 58 | 94.754605161 | 0.7 | HE22 |  |
| 59 | 91.187562936 | 50.682577356 | SiO2 |  |
| 60 | 130.370092405 | 0.700941997 | HE22 |  |
| 61 | 82.829181894 | 56.332404098 | SiO2 |  |
| 62 | 1067.571768894 | 1.722932437 | HE22 |  |
| 63 | infinity | 5 | SiO2 |  |
| 64 | infinity | 12.00032 | L710 |  |

FK5 is FK5 with the index 1.50393369; SiO2 is fused silica with the index 1.47449062; LLF1 is LLF1
with the index 1.57916392. L710 is air with the index 0.999982. HE22 is helium with the index
0.999756.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 21 | 10.1373 | 4.0139591E-08 | 1.1813452E-13 | 4.5259406E-17 | -2.9594697E-21 | 1.1174026E-24 | -6.2923812E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12.00032 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken.
- The numerical aperture is not printed for this table. The text prints 0.65 for the older lens of
  the same kind, and this value fits the printed half diameters of the lenses.
- A helper plane in front of the wafer is joined with the last distance.
- Aperture: the numerical aperture at the object is the one at the image times the magnification.
- Field: the printed half diameter of the object plane.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
