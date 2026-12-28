# Zoom lens, 17 elements, 11.3 to 22 mm, f/2.89

- lens: US12461348B2/example-4
- source: US12461348B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.3 to 22
- f_number: 2.89
- half_field_deg: 59.44 to 44.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 6 aspheric surfaces. The focal length is 11.3 to 22 mm at f/2.89,
with a half field of 59.44 to 44.52 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d10 | d12 | d23 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 11.3 | 2.89 | 59.44 | 29.39 | 2.1 | 4.88 | 1 | 1.61 | 13.5 |
| 2 | 14.97 | 2.89 | 55.32 | 16.54 | 2.1 | 4.88 | 2.19 | 6.66 | 12.41 |
| 3 | 22 | 2.89 | 44.52 | 3.44 | 2.53 | 4.45 | 4.27 | 15.52 | 10.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.655 | 2 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 18.553 | 10.14 | air | asphere |
| 3 | 43.354 | 1 | 1.963 / 24.1 | element 2 |
| 4 | 18.994 | 9.15 | air |  |
| 5 | 54.034 | 1 | 1.5927 / 35.3 | element 3 |
| 6 | 26.677 | 8.97 | air |  |
| 7 | -33.675 | 0.8 | 1.497 / 81.5 | element 4 |
| 8 | 35.482 | 6.14 | 1.85883 / 30 | element 5 |
| 9 | -84.554 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 123.998 | 1.7 | 1.85025 / 30.1 | element 6 |
| 12 | -234.488 | d12 | air |  |
| 13 | 26.749 | 1 | 1.8081 / 22.8 | element 7, asphere |
| 14 | 13.432 | 7.73 | 1.8061 / 40.7 | element 8 |
| 15 | 83.403 | 0.67 | air |  |
| 16 | 495.726 | 0.5 | 2.001 / 29.1 | element 9 |
| 17 | 13.374 | 4.37 | 1.94594 / 18 | element 10 |
| 18 | 28.803 | 0.1 | air |  |
| 19 | 18.829 | 6.49 | 1.43875 / 94.7 | element 11 |
| 20 | -34.371 | 0.1 | air | asphere |
| 21 | 16.112 | 0.5 | 2.0509 / 26.9 | element 12 |
| 22 | 11.216 | 8.27 | 1.43875 / 94.7 | element 13 |
| 23 | 373.115 | d23 | air |  |
| 24 | 31.589 | 0.9 | 1.883 / 40.8 | element 14 |
| 25 | 20.666 | 4.64 | air |  |
| 26 | -27.639 | 1.2 | 1.804 / 46.5 | element 15, asphere |
| 27 | -31.668 | d27 | air | asphere |
| 28 | -110.63 | 1 | 1.8061 / 33.3 | element 16 |
| 29 | -432.539 | 6.5 | 1.59282 / 68.6 | element 17 |
| 30 | -34.154 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.84489E-07 | -1.74958E-08 | 4.77183E-11 | -6.77556E-14 | 5.30183E-17 | -1.85401E-20 |
| 2 | -0.916996 | 9.24051E-06 | -2.08874E-08 | 6.43752E-11 | -1.33742E-13 | 3.26127E-16 | -3.48263E-19 |
| 13 | 0 | -3.08173E-06 | -9.07213E-09 | 3.76703E-11 | -9.38527E-14 | 0 | 0 |
| 20 | 0 | 1.39904E-05 | 6.25811E-09 | -8.77158E-10 | 1.49936E-11 | -6.74357E-14 | 0 |
| 26 | 0 | 1.02392E-04 | -1.8687E-07 | -5.03914E-09 | 3.67314E-11 | -3.01596E-14 | 0 |
| 27 | 0 | 1.16632E-04 | -1.10396E-08 | -7.02472E-09 | 5.73923E-11 | -1.51353E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.44 deg, position 1 | 19.14 | mm | 0.383 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14.97 | mm | 0.0599 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.41 | mm | 0.0496 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 55.32 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 22 | mm | 0.088 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 44.52 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 17.2585), `ih_3` (calculated 22.7743): the printed height
  is that without distortion.
