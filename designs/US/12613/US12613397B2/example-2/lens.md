# Camera lens, 14 elements, 56.71 mm, f/1.75

- lens: US12613397B2/example-2
- source: US12613397B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.71
- f_number: 1.75
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 56.71 mm at f/1.75, with a half field of
26.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2683436.0484 | 1.7 | 1.59551 / 39.22 | element 1 |
| 2 | 52.1606 | 3.5004 | air |  |
| 3 | 54.7868 | 3.3143 | 1.95375 / 32.32 | element 2 |
| 4 | 86.595 | 13.91 | air |  |
| 5 | 54.0068 | 4.0585 | 2.0509 / 26.94 | element 3 |
| 6 | 379.3274 | 1.2366 | air |  |
| 7 | 44.3002 | 5.3152 | 1.55032 / 75.5 | element 4 |
| 8 | -258.607 | 1.3 | 1.7888 / 28.43 | element 5 |
| 9 | 44.3711 | 4.9717 | air |  |
| 10 | infinity | 9.3781 | air | stop |
| 11 | -63.6932 | 2.3967 | 1.76709 / 49.2 | element 6, asphere |
| 12 | -34.8945 | 0.7845 | air | asphere |
| 13 | -34.818 | 1.3 | 1.6398 / 34.57 | element 7 |
| 14 | 23.387 | 11.8713 | 1.59282 / 68.62 | element 8 |
| 15 | -28.3235 | 0.7021 | air |  |
| 16 | -27.2683 | 1.22 | 1.7888 / 28.43 | element 9 |
| 17 | 58.4149 | 7.2942 | 2.00069 / 25.46 | element 10 |
| 18 | -41.3633 | 2.27 | air |  |
| 19 | 79.5623 | 7.5595 | 1.8707 / 40.73 | element 11 |
| 20 | -46.4033 | 1.42 | 1.61293 / 36.96 | element 12 |
| 21 | 47.7818 | 5.1816 | air |  |
| 22 | -111.5723 | 1.3001 | 1.51742 / 52.15 | element 13 |
| 23 | -1052.3824 | 4.9454 | air |  |
| 24 | -333.2323 | 3.389 | 1.68948 / 31.02 | element 14, asphere |
| 25 | infinity | 17.4405 | air | asphere |
| 26 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.0974 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | -1.1091221E-05 | -4.602295E-08 | 1.1393622E-09 | -2.1623271E-11 | 2.5734564E-13 | -1.8879788E-15 | 8.3591694E-18 |
| 12 | 0 | -4.1964228E-06 | -4.5023683E-08 | 1.2711518E-09 | -2.4905329E-11 | 3.0059308E-13 | -2.2136739E-15 | 9.7594212E-18 |
| 24 | 0 | -2.7093576E-05 | -6.8177977E-08 | 9.5883694E-10 | -8.7439882E-12 | 5.0516402E-14 | -1.8307996E-16 | 3.9939745E-19 |
| 25 | 0 | -2.2645761E-05 | -8.2927276E-08 | 1.0710957E-09 | -7.7997014E-12 | 3.5709746E-14 | -1.0194324E-16 | 1.7448327E-19 |

| surface | A18 | A20 |
|---|---|---|
| 11 | -2.0516029E-20 | 2.1467541E-23 |
| 12 | -2.3703306E-20 | 2.4425649E-23 |
| 24 | -4.712995E-22 | 2.276122E-25 |
| 25 | -1.6083342E-22 | 5.9854428E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.71 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from surface 25, plane plates counted as thickness / index |  | 20.65 | mm | 0.0826 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, surface of
  the back focus.
