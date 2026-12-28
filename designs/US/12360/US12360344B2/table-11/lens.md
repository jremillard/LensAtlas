# Wide-angle lens, 7 elements, 5.801 mm

- lens: US12360344B2/table-11
- source: US12360344B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.801
- f_number: not given
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens and
electronic device". It has 7 elements and 6 aspheric surfaces. The focal length is 5.801 mm, with a
half field of 53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.3056 | 2 | 1.77 / 49.61 | element 1 |
| 2 | 7.1466 | 7.0799 | air |  |
| 3 | -6.4883 | 5 | 1.59 / 61.16 | element 2, asphere |
| 4 | -8.0322 | 5.2905 | air | asphere |
| 5 | 12.7549 | 2.7799 | 1.62 / 63.41 | element 3 |
| 6 | -119.8258 | 4.3579 | air |  |
| 7 | infinity | 1.1074 | air | stop in the patent, stop |
| 8 | 12.3068 | 2.0953 | 1.59 / 61.16 | element 4, asphere |
| 9 | -40.3547 | 1.1414 | air | asphere |
| 10 | -46.1894 | 1.2 | 1.76 / 27.55 | element 5 |
| 11 | 5.7421 | 3.1066 | 1.57 / 56.06 | element 6 |
| 12 | -21.4927 | 1.5 | air |  |
| 13 | 63.2651 | 5.1696 | 1.59 / 61.16 | element 7, asphere |
| 14 | 67.88 | 0.3259 | air | asphere |
| 15 | infinity | 1.046 | 1.52 / 64.21 |  |
| 16 | infinity | 1.5233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.208 | 3E-04 | 3.16E-06 | 3.65E-09 | 2.2E-09 | -2.93E-11 | 3.31E-13 |
| 4 | -0.194 | 1.63E-04 | 2.36E-06 | -3.52E-08 | 1.53E-09 | -2.58E-11 | 1.42E-13 |
| 8 | -6.24 | 4.16E-04 | -3.03E-05 | 1.06E-06 | -9.27E-08 | 2E-10 | 2.67E-13 |
| 9 | 32.9 | 7.55E-05 | -2.23E-05 | -1.31E-07 | -4.52E-08 | 3.6E-10 | -2.62E-12 |
| 13 | -110 | -6.72E-04 | -3.82E-05 | 6.16E-07 | -7.82E-08 | 6.24E-10 | 1.33E-12 |
| 14 | 98.5 | -9.07E-04 | -3.36E-05 | 3.26E-07 | 1.14E-08 | -1.89E-10 | 5.37E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8006 | mm | 0.0232 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 53 deg | 5.051 | mm | 0.101 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- H = 10.102 from Table 25-a is taken as the full image diameter (as a half height it would exceed
  f·tan 53°).
