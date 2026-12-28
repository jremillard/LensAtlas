# Zoom lens, 14 elements, 4.3 to 187 mm, f/2.87 to 7.07

- lens: US8792047B2/example-6
- source: US8792047B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 187
- f_number: 2.87 to 7.07
- half_field_deg: 37.76 to 1.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 4.3 to 187 mm
at f/2.87 to 7.07, with a half field of 37.76 to 1.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d22 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 2.87 | 37.76 | 0.78 | 32.19 | 12.02 | 1.9 | 3.6 | 9.2 |
| 2 | 12.73 | 5 | 16.94 | 16.76 | 12.78 | 5.16 | 6.25 | 2.81 | 17.46 |
| 3 | 187 | 7.07 | 1.19 | 62.4 | 0.84 | -0.5 | 3.74 | 25.35 | 14.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.178 | 1 | 1.8061 / 33.3 | element 1 |
| 2 | 53.71 | 5.65 | 1.497 / 81.5 | element 2 |
| 3 | -151.935 | 0.18 | air |  |
| 4 | 46.687 | 3 | 1.59282 / 68.6 | element 3 |
| 5 | 136.973 | d5 | air |  |
| 6 | 224.284 | 0.7 | 1.883 / 40.8 | element 4, asphere |
| 7 | 8.432 | 4.48 | air | asphere |
| 8 | -34.395 | 0.5 | 1.804 / 46.6 | element 5 |
| 9 | 28.199 | 0.2 | air |  |
| 10 | 16.766 | 2 | 1.94595 / 18 | element 6 |
| 11 | 85.065 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.843 | 3 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -71.895 | 2.09 | air | asphere |
| 15 | 24.025 | 0.5 | 1.64769 / 33.8 | element 8 |
| 16 | 11.017 | 0.35 | air |  |
| 17 | 17.894 | 0.5 | 1.804 / 46.6 | element 9 |
| 18 | 7.506 | 2.4 | 1.48749 / 70.2 | element 10 |
| 19 | -45.32 | 0.3 | air |  |
| 20 | -512.184 | 0.5 | 1.43875 / 94.9 | element 11 |
| 21 | 40.427 | 0.5 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 26.209 | 1.5 | 1.48749 / 70.2 | element 12 |
| 24 | 34.836 | d24 | air |  |
| 25 | 28.083 | 2.5 | 1.7495 / 35.3 | element 13 |
| 26 | -23.563 | 0.5 | 1.94595 / 18 | element 14 |
| 27 | -89.484 | d27 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -10544.8 | 1.39626E-05 | 3.87206E-07 | -9.23386E-09 | 3.70772E-11 | 6.86907E-14 |
| 7 | 0.0128834 | -1.05471E-04 | 3.73155E-06 | -1.97267E-08 | -1.10223E-09 | 6.60991E-12 |
| 13 | -0.617378 | 2.53617E-05 | -2.27818E-06 | -1.35745E-08 | 2.62605E-10 | 0 |
| 14 | 136.688 | 1.10383E-04 | -1.99129E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.73 | mm | 0.0429 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.76 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 12.73 | mm | 0.0509 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.99 | mm | 0.076 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.94 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 187 | mm | 0.748 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.11 | mm | 0.0935 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.19 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.86442): the printed height is that without distortion.
