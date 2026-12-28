# Zoom lens, 11 elements, 18.55 to 53.405 mm, f/3.59 to 5.74

- lens: US9250425B2/embodiment-1
- source: US9250425B2
- example: Numerical Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.55 to 53.405
- f_number: 3.59 to 5.74
- half_field_deg: 39.13 to 14.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Zoom lens and electronic device
including the same". It has 11 elements and 5 aspheric surfaces. The focal length is 18.55 to 53.405
mm at f/3.59 to 5.74, with a half field of 39.13 to 14.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 18.55 | 3.59 | 39.13 | 34.227 | 4.903 | 2.492 | 1.903 |
| 2 | 31.477 | 4.62 | 24.79 | 17.643 | 2.328 | 1.501 | 22.052 |
| 3 | 53.405 | 5.74 | 14.88 | 1.2 | 3.617 | 4.095 | 34.613 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.336 | 1.2 | 1.72916 / 54.67 | element 1 |
| 2 | 17.377 | 7.021 | air |  |
| 3 | 231.666 | 1.2 | 1.58313 / 59 | element 2, asphere |
| 4 | 21.665 | 4.096 | air | asphere |
| 5 | 26.995 | 3.811 | 1.8061 / 33.27 | element 3 |
| 6 | 70.117 | d6 | air |  |
| 7 | 16.358 | 3.432 | 1.68997 / 53 | element 4, asphere |
| 8 | -72.661 | 0.872 | air | asphere |
| 9 | 95.614 | 0.8 | 1.6727 / 32.17 | element 5 |
| 10 | 18.418 | 2.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 43.117 | 1 | 1.68475 / 31.22 | element 6, asphere |
| 13 | 17.933 | 4.27 | 1.497 / 81.61 | element 7 |
| 14 | -17.933 | d14 | air |  |
| 15 | -147.518 | 1.541 | 1.84666 / 23.78 | element 8 |
| 16 | -23.382 | 1 | 1.80611 / 40.73 | element 9 |
| 17 | 27.038 | d17 | air |  |
| 18 | 132.937 | 2.731 | 1.72916 / 54.67 | element 10 |
| 19 | -53.118 | 1 | 1.69895 / 30.05 | element 11 |
| 20 | -348.465 | 18 | air |  |
| 21 | infinity | 2 | 1.5168 / 64.2 |  |
| 22 | infinity | 3.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.25E-05 | -7.58E-08 | 1.5E-10 |
| 4 | 0 | 1.32E-05 | -8.8E-08 | 2.65E-11 |
| 7 | 0 | -2.03E-05 | -2E-08 | 6.03E-10 |
| 8 | 0 | 1.51E-05 | 8.77E-08 | 8.92E-11 |
| 12 | 0 | -4.3E-05 | 1.51E-08 | -7.98E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.13 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 31.477 | mm | 0.126 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.79 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 53.405 | mm | 0.214 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.88 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
