# Zoom lens, 17 elements, 10 to 17.46 mm, f/4.12

- lens: US11644654B2/example-3
- source: US11644654B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 17.46
- f_number: 4.12
- half_field_deg: 65.19 to 51.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 3 aspheric surfaces. The focal length is 10 to 17.46 mm at f/4.12,
with a half field of 65.19 to 51.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d13 | d30 |
|---|---|---|---|---|---|---|
| 1 | 10 | 4.12 | 65.19 | 28.13 | 0.6 | 14.19 |
| 2 | 15 | 4.12 | 55.27 | 5.98 | 4.64 | 21.45 |
| 3 | 17.46 | 4.12 | 51.1 | 1.95 | 3.56 | 25.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.757 | 2.9 | 1.804 / 46.6 | element 1 |
| 2 | 21.728 | 9.56 | air | asphere |
| 3 | 58.586 | 2.3 | 1.497 / 81.5 | element 2 |
| 4 | 26.194 | 8.01 | air |  |
| 5 | 43.199 | 2.1 | 2.00069 / 25.5 | element 3, asphere |
| 6 | 20.025 | 6.81 | air |  |
| 7 | 101.582 | 1.3 | 2.0509 / 26.9 | element 4 |
| 8 | 50.077 | 4.36 | air |  |
| 9 | -62.903 | 1.15 | 1.59522 / 67.7 | element 5 |
| 10 | 78.309 | 0.15 | air |  |
| 11 | 41.742 | 6.07 | 1.85478 / 24.8 | element 6 |
| 12 | -76.743 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 32.12 | 0.65 | 1.95906 / 17.5 | element 7 |
| 15 | 11.507 | 4.35 | 1.85025 / 30.1 | element 8 |
| 16 | -521.297 | 0.72 | air |  |
| 17 | -31.863 | 0.65 | 1.883 / 40.8 | element 9 |
| 18 | 16.11 | 5.3 | 1.92286 / 20.9 | element 10 |
| 19 | -56.286 | 2.65 | air |  |
| 20 | 15.555 | 0.95 | 2.0509 / 26.9 | element 11 |
| 21 | 12.417 | 7.4 | 1.497 / 81.5 | element 12 |
| 22 | -68.881 | 0.15 | air |  |
| 23 | 18.72 | 0.95 | 2.0509 / 26.9 | element 13 |
| 24 | 10.177 | 11.14 | 1.497 / 81.5 | element 14 |
| 25 | -23.164 | 0.98 | air |  |
| 26 | -20.472 | 1.2 | 1.90043 / 37.4 | element 15 |
| 27 | 20.45 | 7.71 | 1.497 / 81.5 | element 16 |
| 28 | -51.355 | 0.77 | air | asphere |
| 29 | 66.644 | 2.3 | 1.89286 / 20.4 | element 17 |
| 30 | 186.394 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.631584 | -1.31185E-06 | -1.75654E-08 | 4.57968E-11 | -1.01078E-13 | 9.23023E-17 | -3.08376E-20 |
| 5 | 0 | -1.10225E-05 | 1.66949E-08 | -1.1421E-10 | 3.213E-13 | -4.00887E-16 | 1.82668E-19 |
| 28 | 0 | 2.88197E-05 | 7.61765E-08 | -5.1102E-10 | -3.27489E-12 | 3.11603E-14 | -1.19975E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.19 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 65.19 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.45 | mm | 0.0858 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 55.27 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.02 | mm | 0.1 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 51.1 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.2073), `ih_3` (calculated 22.278): the printed height is
  that without distortion.
