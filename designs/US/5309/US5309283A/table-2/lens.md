# Projection lens for a television tube, 112.8 mm, F/1.2

- lens: US5309283A/table-2
- source: US5309283A
- example: Table 2, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Hybrid, color-corrected,
projection TV lens system". It throws the picture of a bright one-color tube on a large screen. A
weak front lens with aspheres corrects the errors of the wide beam, the lenses in the middle do the
work, and a strong negative lens stands at the tube. Plastic lenses with aspheres and glass lenses
share the work, and a pair of glasses corrects the colors. The table runs from the screen to the
tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at the e line (546.1 nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | F-number | d4 | d15 | object distance |
|---|---|---|---|---|---|---|
| 1 | 112.81 | -0.1034 | 1.205 | 3.4631 | 46.895 | 1237.745 |
| 2 | 114.106 | -0.0884 | 1.204 | 3.8947 | 45.5305 | 1438.321 |
| 3 | 115.943 | -0.0675 | 1.208 | 4.3503 | 43.6243 | 1866.453 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.6311 | 12 | F2 |  |
| 2 | 215.9846 | 14.48 | air |  |
| 3 | -7999.9995 | 8.95 | ACRYLIC | asphere |
| 4 | -10000 | d4 | air | asphere |
| 5 | 81.6517 | 9.5 | ACRYLIC | asphere |
| 6 | 84.3595 | 9.54 | air | asphere |
| 7 | -278.1134 | 5.81 | FD10 |  |
| 8 | 107.8228 | 0.04 | air |  |
| 9 | 108.1114 | 24.02 | BACD18 |  |
| 10 | -175.6724 | 0.2 | air |  |
| 11 | 99.2294 | 22.43 | BACD5 |  |
| 12 | -262.3674 | 5.7 | air |  |
| 13 | infinity | 24.92 | air |  |
| 14 | 230.5045 | 9 | ACRYLIC | asphere |
| 15 | 176.1671 | d15 | air | asphere |
| 16 | -56.8907 | 4 | ACRYLIC | asphere |
| 17 | -65 | 8.7 | 1.439 / 55 | cooling liquid |
| 18 | infinity | 6.5 | 1.539 / 59 | glass of the tube |
| 19 | infinity | 0.01358 | air |  |

Index at 546.1 nm: F2 1.62409, ACRYLIC 1.49354, FD10 1.73432, BACD18 1.64129, BACD5 1.59142. The
others are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -9.886E-07 | -2.6896E-10 | 1.2498E-13 | -2.5084E-17 | 3.6623E-21 | -5.9268E-25 |
| 4 | 0 | -1.4553E-06 | 2.8456E-11 | 2.1158E-14 | 6.3499E-18 | -4.6971E-21 | 4.9069E-25 |
| 5 | 0 | -1.6432E-06 | -1.747E-10 | -2.1052E-14 | -1.8528E-17 | 1.107E-20 | -1.3667E-24 |
| 6 | 0 | -1.1457E-06 | -4.4805E-10 | 8.7303E-14 | -3.1968E-17 | 1.4592E-20 | -2.0953E-24 |
| 14 | 0 | 5.9142E-07 | -5.9613E-10 | 1.8671E-14 | 5.3147E-17 | -1.9296E-20 | 6.892E-25 |
| 15 | 0 | 1.2573E-06 | -6.2446E-10 | 2.0316E-13 | -9.9458E-27 | 4.9342E-20 | -9.8733E-24 |
| 16 | 0 | -1.5543E-06 | 2.4641E-09 | -1.4266E-12 | 3.3578E-16 | 6.7132E-21 | -8.1106E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 112.81 | mm | 0.22562 | printed | Table 2 |
| magnification_1 | magnification | position 1 | -0.1034 |  | 0.000414 | printed | Table 2 |
| f_2 | focal length | position 2 | 114.106 | mm | 0.228212 | printed | Table 2 |
| magnification_2 | magnification | position 2 | -0.0884 |  | 0.000354 | printed | Table 2 |
| f_3 | focal length | position 3 | 115.943 | mm | 0.231886 | printed | Table 2 |
| magnification_3 | magnification | position 3 | -0.0675 |  | 0.00027 | printed | Table 2 |
| bf_3 | paraxial image from the last surface of the table | position 3 | 0.01358 | mm | 0.13 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- F-number: the patent prints the working F-number for the close screen, 1.33 and 1.31 and 1.29.
  Here it is divided by 1 + magnification, which gives the F-number for a far object.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
