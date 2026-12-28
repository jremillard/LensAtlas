# Zoom lens, 17 elements, 10 to 120 mm, f/2.8 to 4.5

- lens: US10095010B2/embodiment-4
- source: US10095010B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 120
- f_number: 2.8 to 4.5
- half_field_deg: 32.17 to 3.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 5 aspheric surfaces. The focal length is 10 to 120 mm at
f/2.8 to 4.5, with a half field of 32.17 to 3.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.8 | 32.17 | 0.86 | 40.38 | 10.39 | 1.35 | 16.22 |
| 2 | 73.07 | 4.36 | 5.78 | 33.68 | 7.56 | 2.1 | 10.36 | 15.49 |
| 3 | 120 | 4.5 | 3.53 | 39.7 | 1.54 | 1.88 | 12.18 | 13.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.966 | 1.5 | 1.9165 / 31.6 | element 1 |
| 2 | 48.44 | 6.88 | 1.59522 / 67.7 | element 2 |
| 3 | -349.456 | 0.16 | air |  |
| 4 | 46.108 | 4.78 | 1.59522 / 67.7 | element 3 |
| 5 | 330.108 | d5 | air |  |
| 6 | 41.904 | 1 | 1.85135 / 40.1 | element 4 |
| 7 | 15.01 | 4.91 | air | asphere |
| 8 | -27.537 | 0.75 | 1.59522 / 67.7 | element 5 |
| 9 | 19.154 | 2.8 | 1.95906 / 17.5 | element 6 |
| 10 | 53.022 | 2.6 | air |  |
| 11 | -18.512 | 0.7 | 1.6968 / 55.5 | element 7 |
| 12 | -36.45 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 16.949 | 4.64 | 1.59349 / 67 | element 8, asphere |
| 15 | -118.473 | 3.51 | air |  |
| 16 | 75.509 | 1 | 1.738 / 32.3 | element 9 |
| 17 | 16.049 | 1.01 | air |  |
| 18 | 18.064 | 3.04 | 1.59349 / 67 | element 10, asphere |
| 19 | -79.933 | 0.31 | air |  |
| 20 | 34.055 | 2.96 | 1.497 / 81.5 | element 11 |
| 21 | -16.71 | 0.94 | 1.65412 / 39.7 | element 12 |
| 22 | -36.147 | d22 | air |  |
| 23 | -403.662 | 2.2 | 1.95906 / 17.5 | element 13, asphere |
| 24 | -30.092 | 0.7 | 1.883 / 40.8 | element 14 |
| 25 | 14.513 | d25 | air |  |
| 26 | -74.834 | 2.2 | 1.43875 / 94.9 | element 15 |
| 27 | -52.445 | 0.19 | air | asphere |
| 28 | 16.043 | 6.09 | 1.43875 / 94.9 | element 16 |
| 29 | -42.115 | 0.74 | 1.89286 / 20.4 | element 17 |
| 30 | -56.899 | 5 | air |  |
| 31 | infinity | 2.35 | 1.51633 / 64.1 |  |
| 32 | infinity | 3.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0.246057 | -4.69144E-06 | -4.51637E-08 | 6.16198E-10 |
| 14 | -0.356247 | -8.83698E-06 | -5.57216E-08 | 1.08274E-10 |
| 18 | 0.73659 | -5.33833E-05 | -7.60453E-09 | -3.80882E-10 |
| 23 | -518.031 | 1.09452E-05 | -7.23986E-08 | 5.22786E-10 |
| 27 | 13.8843 | 2.42121E-05 | -7.83006E-08 | 7.86833E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.98 | mm | 0.0399 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.17 deg, position 1 | 6.29 | mm | 0.126 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 73.07 | mm | 0.292 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.98 | mm | 0.0399 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.78 deg, position 2 | 7.4 | mm | 0.148 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.98 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.53 deg, position 3 | 7.4 | mm | 0.148 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 5.58909): the printed height is that without distortion.
