# Zoom lens, 11 elements, 250 to 600 mm, f/7.63 to 11.33

- lens: US12372764B2/example-5
- source: US12372764B2
- example: Numerical Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 250 to 600
- f_number: 7.63 to 11.33
- half_field_deg: 4.95 to 2.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 250 to 600 mm at f/7.63
to 11.33, with a half field of 4.95 to 2.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 250 | 7.63 | 4.95 | 65.81 | 78.31 | 10.19 | 20 | 10 | 70.11 |
| 2 | 416.21 | 9.8 | 2.98 | 83.22 | 42.49 | 7.87 | 10.35 | 14.43 | 113.47 |
| 3 | 600 | 11.33 | 2.07 | 102.6 | 2.62 | 5.28 | 1 | 17.98 | 161.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.922 | 6.75 | 1.59349 / 67 | element 1 |
| 2 | 271.327 | 0.15 | air |  |
| 3 | 125.88 | 1.9 | 1.78885 / 48.6 | element 2 |
| 4 | 55.716 | 8.5 | 1.43875 / 94.7 | element 3 |
| 5 | 1162.628 | d5 | air |  |
| 6 | -677.896 | 1 | 1.804 / 46.5 | element 4 |
| 7 | 25.832 | 2.85 | 1.8061 / 33.3 | element 5 |
| 8 | 100.072 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 27.834 | 3.38 | 1.497 / 81.5 | element 6 |
| 11 | 164.466 | 3.11 | air |  |
| 12 | -115.909 | 1.3 | 2.0509 / 26.9 | element 7 |
| 13 | 282.269 | d13 | air |  |
| 14 | 328.394 | 4 | 1.5311 / 55.9 | element 8, asphere |
| 15 | -36.741 | d15 | air | asphere |
| 16 | 475.166 | 2.17 | 1.64769 / 33.8 | element 9 |
| 17 | -39.03 | 0.95 | 1.618 / 63.4 | element 10 |
| 18 | 36.189 | d18 | air |  |
| 19 | -66.132 | 1.5 | 1.497 / 81.5 | element 11 |
| 20 | -278.665 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -1.26376E-05 | -1.19115E-08 | 2.37456E-10 | -3.2547E-12 | 1.12982E-14 |
| 15 | 0 | -3.00508E-06 | -9.30388E-09 | 2.40835E-10 | -3.30499E-12 | 1.15799E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 250 | mm | 1 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 70.11 | mm | 0.28 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 4.95 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 416.21 | mm | 1.66 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 113.47 | mm | 0.454 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.98 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 600 | mm | 2.4 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 161.73 | mm | 0.647 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.07 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height,
  thicknesses.
- The telephoto d13 is misprinted as 5.79 and is read as 5.28, which gives the printed overall
  length 329.37.
- **Doubtful value** `ih_1` (calculated 22.2767): the printed height is that without distortion.
