# Projection lens for a television tube, 115.3 mm, F/1.2

- lens: US5309283A/table-3
- source: US5309283A
- example: Table 3, in text.md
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

| position | focal length | magnification | F-number | d6 | d15 | object distance |
|---|---|---|---|---|---|---|
| 1 | 115.34 | -0.104 | 1.187 | 10.01 | 62.943 | 1256.945 |
| 2 | 116.624 | -0.0889 | 1.185 | 9.912 | 61.549 | 1460.981 |
| 3 | 117.292 | -0.081 | 1.184 | 9.82 | 60.828 | 1597.837 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.4754 | 12 | F2 |  |
| 2 | 277.4563 | 11.25064 | air |  |
| 3 | -362.254 | 8.95 | ACRYLIC | asphere |
| 4 | -10000.0003 | 6.23262 | air | asphere |
| 5 | 95.1559 | 9.5 | ACRYLIC | asphere |
| 6 | 114.6883 | d6 | air | asphere |
| 7 | -183.5783 | 5.81 | FD4 |  |
| 8 | 133.0004 | 0.0581 | air |  |
| 9 | 133.6571 | 24.5 | BACD18 |  |
| 10 | -144.8999 | 0.29051 | air |  |
| 11 | 101.0721 | 24.54 | BACD5 |  |
| 12 | -252.3185 | 7.5799 | air |  |
| 13 | infinity | 11.96 | air |  |
| 14 | 8217.9383 | 9 | ACRYLIC | asphere |
| 15 | 1619.345 | d15 | air | asphere |
| 16 | -56.2553 | 4 | ACRYLIC | asphere |
| 17 | -64 | 8.7 | 1.439 / 55 | cooling liquid |
| 18 | infinity | 6.5 | 1.539 / 59 | glass of the tube |
| 19 | infinity | -0.00836 | air |  |

Index at 546.1 nm: F2 1.62409, ACRYLIC 1.49354, FD4 1.76168, BACD18 1.64129, BACD5 1.59142. The
others are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -6.9823E-08 | -1.5779E-10 | 3.5786E-14 | -6.6428E-18 | -3.8768E-22 | 4.4036E-26 |
| 4 | 0 | -9.0655E-07 | 1.2787E-10 | -5.6625E-14 | -3.3908E-18 | 4.9946E-21 | -7.4294E-25 |
| 5 | 0 | -2.21E-06 | -2.7678E-10 | 2.5345E-14 | -6.7425E-18 | 2.125E-20 | -4.29E-24 |
| 6 | 0 | -1.2342E-06 | -5.8818E-10 | 2.0832E-13 | -1.4382E-17 | 4.5399E-21 | -1.2189E-24 |
| 14 | 0 | 9.2565E-07 | -1.9511E-10 | 8.0925E-14 | -1.9906E-17 | -1.0724E-21 | 7.4724E-25 |
| 15 | 0 | 1.2475E-06 | 3.6575E-12 | -6.6269E-14 | 8.209E-17 | -3.3044E-20 | 5.7284E-24 |
| 16 | 0 | -1.1479E-06 | 1.2418E-09 | -7.3658E-13 | 3.5451E-16 | -1.0642E-19 | 1.6094E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 115.34 | mm | 0.23068 | printed | Table 3 |
| magnification_1 | magnification | position 1 | -0.104 |  | 0.000416 | printed | Table 3 |
| f_2 | focal length | position 2 | 116.624 | mm | 0.233248 | printed | Table 3 |
| magnification_2 | magnification | position 2 | -0.0889 |  | 0.000356 | printed | Table 3 |
| f_3 | focal length | position 3 | 117.292 | mm | 0.234584 | printed | Table 3 |
| magnification_3 | magnification | position 3 | -0.081 |  | 0.000324 | printed | Table 3 |
| bf_3 | paraxial image from the last surface of the table | position 3 | -0.00836 | mm | 0.17 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: one term is printed as -4.29E5E-24. It is read as -4.29E-24.
- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- F-number: the patent prints the working F-number for the close screen, 1.31 and 1.29 and 1.28.
  Here it is divided by 1 + magnification, which gives the F-number for a far object.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
