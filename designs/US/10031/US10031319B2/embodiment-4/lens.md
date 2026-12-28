# Miniature camera lens, 6 elements, 3.894 mm, f/1

- lens: US10031319B2/embodiment-4
- source: US10031319B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.894
- f_number: 1
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.894 mm at
f/1, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.43957089 | 7.551 | 1.661 / 20.4 | element 1, asphere |
| 2 | 7.272587395 | 2.689 | air | asphere |
| 3 | 15.77329662 | 1.204 | 1.565 / 58 | element 2, asphere |
| 4 | 3.652720789 | 4.945 | air | asphere |
| 5 | 250.2993495 | 15.319 | 1.661 / 20.4 | element 3, asphere |
| 6 | 30.10406714 | 0.443 | air | asphere |
| 7 | infinity | -0.392 | air | stop |
| 8 | 11.10344619 | 4.121 | 1.565 / 58 | element 4, asphere |
| 9 | -12.30274886 | 1.489 | air | asphere |
| 10 | 6.804270353 | 4.696 | 1.565 / 58 | element 5, asphere |
| 11 | -19.11884977 | 0.533 | air | asphere |
| 12 | -19.53609373 | 5.418 | 1.661 / 20.4 | element 6, asphere |
| 13 | -18.18195851 | 0.45 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3742203 | -1.134993E-05 | 2.143383E-07 | -2.208273E-09 | 2.834721E-11 |
| 2 | -0.3317222 | -2.972451E-04 | 2.667301E-06 | 5.987771E-08 | 9.966839E-10 |
| 3 | 1.098683 | 2.881603E-05 | 7.230043E-08 | -3.68197E-08 | 1.018979E-10 |
| 4 | -1.247371 | 2.408402E-03 | 1.54862E-05 | -6.379421E-07 | 1.207509E-09 |
| 5 | 24.79424 | -1.081163E-04 | 1.702964E-06 | 1.054936E-07 | -4.275267E-09 |
| 6 | 16.68624 | -1.771239E-04 | 2.140118E-05 | -3.068005E-07 | -7.184557E-09 |
| 8 | -12.10325 | 8.60732E-04 | -7.321599E-06 | 2.655294E-07 | -1.85116E-10 |
| 9 | -6.073039 | -3.880301E-04 | 1.104175E-05 | -2.678925E-07 | 1.854784E-08 |
| 10 | -0.2364919 | -6.788786E-05 | 1.138287E-06 | 2.125748E-08 | 6.449161E-09 |
| 11 | 6.688469 | 2.161091E-04 | -2.819064E-05 | 1.839307E-06 | -2.39024E-08 |
| 12 | 12.78124 | -5.862967E-04 | 5.421206E-06 | 3.945899E-07 | 1.223898E-08 |
| 13 | 17.69843 | 2.908874E-03 | -2.877374E-05 | 7.152595E-06 | -1.897115E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.894 | mm | 0.0156 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -108.84 | mm | 0.871 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.7 | mm | 0.0696 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -52.79 | mm | 0.422 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11 | mm | 0.088 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.47 | mm | 0.0758 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 151.26 | mm | 1.21 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated -53.2438), `f_element6` (calculated 153.087): focal
  length is at the 555 nm reference wavelength while the printed index is d line; at 555 nm the
  thick-lens value agrees.
