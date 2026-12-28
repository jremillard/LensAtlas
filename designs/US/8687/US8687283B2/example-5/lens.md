# Zoom lens, 13 elements, 5.18 to 67.34 mm, f/3.07 to 6.53

- lens: US8687283B2/example-5
- source: US8687283B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 67.34
- f_number: 3.07 to 6.53
- half_field_deg: 33.66 to 2.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 5.18 to 67.34 mm at
f/3.07 to 6.53, with a half field of 33.66 to 2.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 3.07 | 33.66 | 0.62 | 14.56 | 0.83 | 4.56 | 7.37 |
| 2 | 22 | 5.03 | 8.91 | 9.17 | 2.95 | 12.45 | 5.39 | 6.53 |
| 3 | 67.34 | 6.53 | 2.93 | 15.51 | 0.3 | 15.1 | 10.23 | 1.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.379 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 19.194 | 4.81 | 1.497 / 81.5 | element 2 |
| 3 | 194.668 | 0.1 | air |  |
| 4 | 21.494 | 2.71 | 1.7725 / 49.6 | element 3 |
| 5 | 112.144 | d5 | air |  |
| 6 | 174.42 | 1.05 | 1.85135 / 40.1 | element 4 |
| 7 | 6.309 | 3.59 | air | asphere |
| 8 | -12.954 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 22.255 | 0.13 | air |  |
| 10 | 17.073 | 2.21 | 1.94595 / 18 | element 6 |
| 11 | -24.697 | 4.8 | air |  |
| 12 | infinity | 4.9 | air |  |
| 13 | -16.95 | 0.6 | 1.883 / 40.8 | element 7 |
| 14 | -34.945 | d14 | air |  |
| 15 | 8.155 | 2.7 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -25.294 | 1 | air | asphere |
| 17 | infinity | 1 | air | stop |
| 18 | 11.782 | 0.6 | 1.84666 / 23.8 | element 9 |
| 19 | 6.687 | 1.47 | air |  |
| 20 | 12.671 | 3.4 | 1.58144 / 40.8 | element 10 |
| 21 | -9.938 | 0.6 | 1.8061 / 33.3 | element 11 |
| 22 | -37.106 | d22 | air |  |
| 23 | -66.449 | 0.7 | 1.7725 / 49.6 | element 12 |
| 24 | 12.33 | d24 | air |  |
| 25 | 10.58 | 3.91 | 1.48749 / 70.2 | element 13, asphere |
| 26 | -17.28 | d26 | air |  |
| 27 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 28 | infinity | 2.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.130253 | -1.01931E-04 | -8.32531E-06 | 2.65338E-07 | -5.76512E-09 |
| 15 | -0.453654 | -1.16135E-04 | -7.49732E-08 | -1.33482E-08 | 0 |
| 16 | 4.34951 | 1.13151E-04 | 0 | 0 | 0 |
| 25 | 0 | -1.02524E-04 | -8.0923E-07 | -2.07183E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.66 deg, position 1 | 3.45 | mm | 0.069 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.91 deg, position 2 | 3.45 | mm | 0.069 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 67.34 | mm | 0.269 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.93 deg, position 3 | 3.45 | mm | 0.069 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.0618): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 2.74604): printed BF 2.80 is constant over zoom; the
  paraxial focus from the rounded spaces is 2.746.
- **Doubtful value** `bf_3` (calculated 2.71317): printed BF 2.80 is constant over zoom; the
  paraxial focus from the rounded spaces is 2.713.
