# Lithography lens of two fluoride crystals for 157 nm, 4 times smaller, NA 0.845

- lens: US6714280B2/example-2
- source: US6714280B2
- example: Working example 2, Table 3, FIG. 2, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: calcium fluoride, barium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.845
- wavelength_um: 0.15762
- reading: AI

## Description

A reducing lens for making chips, by Nikon. It has 25 lenses and no mirror. 5 of them are of barium
fluoride and the others of calcium fluoride. The two crystals together correct the color error, so
the laser may have a wider spectrum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.62 nm, the wavelength of the patent: CaF2 1.5593067 and BaF2 1.65669.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 48.2872 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.21125.
- Field: image heights up to 11.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 657.3524 | 23.8362 | CaF2 |  |
| 2 | -224.0596 | 1.0015 | air |  |
| 3 | 234.4929 | 16.9691 | CaF2 |  |
| 4 | 500 | 5.1384 | air | asphere |
| 5 | -983.1117 | 15.1248 | CaF2 |  |
| 6 | 188.1002 | 16.6472 | air |  |
| 7 | -222.6517 | 15 | CaF2 |  |
| 8 | 145.2175504123 | 35.2367 | air | asphere |
| 9 | -101.9787 | 18.8602 | CaF2 |  |
| 10 | -200.0698 | 1.3585 | air |  |
| 11 | -200 | 35.6248 | CaF2 |  |
| 12 | -182.7643 | 0.8522 | air |  |
| 13 | -20993.7187 | 52.8709 | CaF2 |  |
| 14 | -197.8931 | 4.6781 | air |  |
| 15 | 371.5257 | 52.3778 | CaF2 |  |
| 16 | -856.4055 | 2.2677 | air |  |
| 17 | 260 | 47.0873 | CaF2 |  |
| 18 | -24434.3105 | 1 | air |  |
| 19 | 142.5276 | 52.7398 | CaF2 |  |
| 20 | 820.952 | 4.4585 | air |  |
| 21 | 1963.256 | 15.0914 | BaF2 |  |
| 22 | 156.7628 | 22.1711 | air |  |
| 23 | 1332.9423369145 | 24.9355 | BaF2 | asphere |
| 24 | 102.2461 | 36.6848 | air |  |
| 25 | -136.6655 | 44.0306 | BaF2 |  |
| 26 | 701.6293 | 21.1006 | air |  |
| 27 | -248.2828 | 24.2178 | BaF2 |  |
| 28 | -711.7792345526 | 1.1184 | air | asphere |
| 29 | 877.4376 | 56.6143 | CaF2 |  |
| 30 | -128.5042 | 2.2257 | air |  |
| 31 | -142.4514 | 15.3692 | BaF2 |  |
| 32 | 795.9121949667 | 8.5287 | air | asphere |
| 33 | 1531.1511 | 37.2959 | CaF2 |  |
| 34 | -323.8663 | 1 | air |  |
| 35 | 650.245 | 57.2798 | CaF2 |  |
| 36 | -294.613 | 5.4385 | air |  |
| 37 | infinity | 13 | air | stop |
| 38 | 830.6787 | 55.5622 | CaF2 |  |
| 39 | -293.4513 | 5.3586 | air |  |
| 40 | -261.8784 | 25.4887 | CaF2 |  |
| 41 | -559.8408 | 24.3154 | air |  |
| 42 | 428.7719 | 40 | CaF2 |  |
| 43 | 3466.1346 | 0.8496 | air |  |
| 44 | 319.6772 | 40 | CaF2 |  |
| 45 | 2065.072 | 1.5857 | air |  |
| 46 | 210.5081 | 28.0301 | CaF2 |  |
| 47 | 350.3338681764 | 13.6556 | air | asphere |
| 48 | 126.5438 | 42.5905 | CaF2 |  |
| 49 | 802.7599 | 3.8617 | air |  |
| 50 | infinity | 60 | CaF2 |  |
| 51 | infinity | 10.224 | air |  |

CaF2 is calcium fluoride with the index 1.5593067; BaF2 is barium fluoride with the index 1.65669.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -8.79898E-08 | 3.59244E-12 | 5.91607E-17 | 3.16405E-20 | -7.36952E-24 | 8.11124E-28 |
| 8 | 0 | -8.95806E-08 | -2.30112E-12 | 1.54804E-16 | -4.19179E-20 | 3.12122E-24 | -9.01202E-29 |
| 23 | 0 | -2.62649E-08 | 4.38764E-12 | -1.04523E-16 | -2.45661E-20 | 2.52084E-24 | -1.05467E-28 |
| 28 | 0 | 3.27267E-08 | 2.85388E-12 | -1.28836E-17 | -5.92171E-21 | -4.93099E-25 | 2.53467E-29 |
| 32 | 0 | 3.76371E-08 | -1.21844E-12 | 4.74856E-18 | 1.36631E-21 | -6.65549E-26 | 1.27013E-30 |
| 47 | 0 | -2.65725E-08 | 8.98623E-13 | 7.45799E-18 | -1.10623E-21 | 4.73185E-26 | -2.48824E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.845 |  | 0.0084 | printed | text |
| image | paraxial image behind the last surface of the table |  | 10.224 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 5 is printed as 983.1117. With -983.1117 magnification and image
  are right.
- Correction: the distance behind surface 18 is missing in the text. With 1 mm, as at most other
  lenses, magnification and image are as printed.
- The text gives the index of the two materials at 157.62 nm for the first example. It is used for
  all three.
- Aperture: the numerical aperture 0.845 at the image is printed. The one at the object is this
  times the magnification.
- Field: half the printed image diameter of 22.6 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
