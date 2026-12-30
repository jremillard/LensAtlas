# Zoom lens, 5 elements, 4.8 to 4 mm

- lens: US7551365B2/table-4
- source: US7551365B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.8 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sharp Kabushiki Kaisha from the patent "Zoom lens, digital camera and portable
information device". It has 5 elements and 7 aspheric surfaces. The focal length is 4.8 to 4 mm. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d2 | d4 | d5 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 5.377 | -0.5478 | -0 | 6.675e-05 | 2.1678 |
| 2 | 4 | 6 | 2.577 | -0.4622 | 0.0041894 | 1.83746 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.182 | 0.8 | 1.806 / 40.7 | element 1 |
| 2 | 5.377 | d2 | air | asphere |
| 3 | 5.856 | 1.136 | 1.821 / 24.1 | element 2, asphere |
| 4 | 9.185 | d4 | air | asphere |
| 5 | infinity | d5 | air |  |
| 6 | infinity | 0.1 | air | stop |
| 7 | 2.577 | 1.265 | 1.589 / 61.3 | element 3, asphere |
| 8 | -13.859 | 0.307 | air | asphere |
| 9 | 10.811 | 0.9 | 1.847 / 23.8 | element 4 |
| 10 | 2.706 | d10 | air |  |
| 11 | 177.531 | 1.345 | 1.821 / 24.1 | element 5, asphere |
| 12 | -21.120 | 1.806 | air | asphere |
| 13 | infinity | 0.5 | 1.517 / 64.2 | prism, filter or cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5478 | -1.3626E-13 | 6.675E-05 | -7.2294E-06 | 2.5478E-07 |
| 3 | -0.4176 | -5.8212E-04 | -1.4765E-04 | 3.2005E-05 | -1.4571E-07 |
| 4 | -0.7003 | -6.2275E-04 | -2.0603E-04 | 6.6839E-05 | -1.1119E-06 |
| 7 | -0.4622 | 4.1894E-03 | 2.5944E-03 | -2.6155E-04 | 3.8769E-04 |
| 8 | -0.3843 | 1.3565E-02 | 5.9339E-03 | -2.5111E-03 | 1.7132E-03 |
| 11 | -1 | -9.5264E-03 | 5.0957E-04 | 3.8019E-05 | -3.3353E-06 |
| 12 | 0.6999 | -8.7471E-03 | 1.6765E-04 | 5.7223E-05 | -3.0914E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.0941 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 4 | mm | 0.555 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The patent prints other settings, for example for a near object, in a further table. They were not
  read.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5,
  none, 6, 7, 8, 9, 10, 11, 12, 13.
