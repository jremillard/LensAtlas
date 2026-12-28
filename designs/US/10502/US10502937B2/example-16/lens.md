# Zoom lens, 12 elements, 4.25 to 62.42 mm, f/1.63 to 3.57

- lens: US10502937B2/example-16
- source: US10502937B2
- example: Example 16, TABLE-US-00027 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 62.42
- f_number: 1.63 to 3.57
- half_field_deg: 42.2 to 3.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 12 elements and 8 aspheric surfaces. The focal length is
4.25 to 62.42 mm at f/1.63 to 3.57, with a half field of 42.2 to 3.25 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.25 | 1.63 | 42.195 | 0.6 | 42.26 | 12.99 | 1.88 | 8.34 |
| 2 | 16.28 | 2.7 | 12.125 | 24.32 | 18.55 | 4 | 5.49 | 13.71 |
| 3 | 62.42 | 3.57 | 3.245 | 41.59 | 1.27 | 1.2 | 12.74 | 9.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.298 | 1.6 | 2.001 / 29.13 | element 1 |
| 2 | 39.492 | 9.65 | 1.58313 / 59.38 | element 2 |
| 3 | 322.982 | 0.25 | air |  |
| 4 | 43.084 | 6.45 | 1.72916 / 54.68 | element 3 |
| 5 | 212.979 | d5 | air |  |
| 6 | 187.214 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 9.461 | 6.1 | air |  |
| 8 | -24.055 | 0.8 | 1.861 / 37.1 | element 5, asphere |
| 9 | 16.962 | 2.37 | air | asphere |
| 10 | 67.86 | 1 | 1.8515 / 40.78 | element 6 |
| 11 | 17.627 | 5.3 | 2.001 / 29.13 | element 7 |
| 12 | -36.112 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 16.763 | 4.4 | 1.7432 / 49.34 | element 8, asphere |
| 15 | -62.938 | 5 | air | asphere |
| 16 | 36.776 | 1 | 1.85478 / 24.8 | element 9 |
| 17 | 8.799 | 4.4 | 1.497 / 81.54 | element 10 |
| 18 | -33.85 | d18 | air |  |
| 19 | -35 | 1 | 1.53071 / 55.69 | element 11, asphere |
| 20 | 18.994 | d20 | air | asphere |
| 21 | 10.78 | 5 | 1.53071 / 55.69 | element 12, asphere |
| 22 | -22.176 | 1.9 | air | asphere |
| 23 | infinity | 1.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.1 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 3.18725E-05 | -3.12895E-07 | 8.06106E-10 |
| 9 | 0 | -8.07435E-05 | -1.88676E-07 | 1.16509E-09 |
| 14 | 0 | -1.69703E-05 | 0 | 0 |
| 15 | 0 | 2.65035E-05 | 0 | 0 |
| 19 | 0 | 6.59515E-05 | 0 | 0 |
| 20 | 0 | 7.16179E-05 | 0 | 0 |
| 21 | 0 | 4.66141E-05 | 8.70629E-07 | 0 |
| 22 | 0 | 3.82979E-04 | -2.0649E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00027 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.195 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00027 or the text next to it |
| f_2 | focal length | position 2 | 16.28 | mm | 0.0651 | printed | TABLE-US-00027 or the text next to it |
| f_3 | focal length | position 3 | 62.42 | mm | 0.25 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
