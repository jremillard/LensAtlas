# Wide-angle lens, 7 elements, 2.066 mm

- lens: US12287533B2/table-1
- source: US12287533B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.066
- f_number: not given
- half_field_deg: 99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly
and imaging device". It has 7 elements and 6 aspheric surfaces. The focal length is 2.066 mm, with a
half field of 99 degrees.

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
- Half field: 99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.2714 | 1.1031 | 1.78 / 49.62 | element 1 |
| 2 | 5.2036 | 3.4087 | air |  |
| 3 | 15.75 | 0.9 | 1.79 / 47.25 | element 2, asphere |
| 4 | 4.433 | 2.0714 | air | asphere |
| 5 | 162.3933 | 4.26 | 1.49 / 71.4 | element 3 |
| 6 | 5.8889 | 1.9368 | air |  |
| 7 | infinity | 0 | air | stop in the patent, stop |
| 8 | 4.8705 | 2.17 | 1.67 / 56.12 | element 4, asphere |
| 9 | -8.6212 | 1.7421 | air | asphere |
| 10 | 4.67 | 2.7 | 1.5 / 82.1 | element 5 |
| 11 | -3.15 | 0.9 | 1.77 / 25.73 | element 6 |
| 12 | 6.83 | 0.422 | air |  |
| 13 | 4.9 | 2.09 | 1.59 / 61.12 | element 7, asphere |
| 14 | -21.5574 | 0.1485 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.21 |  |
| 16 | infinity | 1.6805 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.1083 | 9.5353E-04 | -4.4066E-05 | -5.7293E-08 | 2.3944E-08 | 2.8166E-10 |
| 4 | -0.1 | 1.9106E-03 | 5.3923E-05 | -4.8911E-07 | -1.6732E-07 | -7.3545E-10 |
| 8 | 0.8057 | -1.3057E-03 | -2.4559E-05 | 6.6165E-09 | -7.4881E-09 | 1.0546E-07 |
| 9 | -15.5425 | -1.7463E-03 | 2.6432E-04 | 1.1092E-05 | -4.3984E-06 | 5.3271E-07 |
| 13 | -1 | -1.7299E-03 | -1.8049E-04 | 3.6232E-05 | -6.5997E-06 | 2.1777E-07 |
| 14 | -135.0504 | 1.4724E-03 | -2.9475E-04 | 4.5532E-05 | -6.5758E-06 | 3.1989E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.0659 | mm | 0.00826 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
