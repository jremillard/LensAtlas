# Camera lens, 5 elements, 17.7437 mm

- lens: US12105262B2/table-25
- source: US12105262B2
- example: Table 25, TABLE-US-00025 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.7437
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
electronic device". It has 5 elements and 4 aspheric surfaces. The focal length is 17.7437 mm, with
a half field of 16.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8543 | 2.3477 | 1.53 / 60.47 | element 1, asphere |
| 2 | 5.9486 | 1.8768 | air | asphere |
| 3 | infinity | 4.3284 | air | stop |
| 4 | 40.3726 | 2.9876 | 1.62 / 63.41 | element 2 |
| 5 | -12.8365 | 0.1 | air |  |
| 6 | 9.3882 | 3.9289 | 1.59 / 61.25 | element 3 |
| 7 | -34.6819 | 3.5539 | 1.74 / 28.29 | element 4 |
| 8 | 6.4194 | 2.3106 | air |  |
| 9 | 93.1278 | 4.9932 | 1.69 / 31.08 | element 5, asphere |
| 10 | -71.3614 | 0.5759 | air | asphere |
| 11 | infinity | 1.05 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 1.6321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.77 | -6.68E-04 | -1.379E-05 | -1.398E-07 | 1.978E-09 | -2.577E-10 |
| 2 | 0.183 | -8.815E-04 | -2.417E-05 | -2.973E-07 | -1.952E-09 | -4.688E-10 |
| 9 | 74 | -3.081E-04 | -3.108E-05 | 3.371E-06 | -2.901E-07 | 4.934E-09 |
| 10 | 81 | -6.605E-04 | 5.536E-07 | -2.451E-07 | -8.397E-10 | 1.329E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.7437 | mm | 0.131 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21, 1.589 for 1.59 / 61.25
  the focal length is 17.66 mm and the rays meet; with the printed ones it is 17.62 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
