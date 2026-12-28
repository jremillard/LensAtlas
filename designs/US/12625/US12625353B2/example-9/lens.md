# Zoom lens, 12 elements, 20.6 to 48.5 mm, f/4.1 to 5.88

- lens: US12625353B2/example-9
- source: US12625353B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 48.5
- f_number: 4.1 to 5.88
- half_field_deg: 46.39 to 24.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and apparatus including the same".
It has 12 elements and 4 aspheric surfaces. The focal length is 20.6 to 48.5 mm at f/4.1 to 5.88,
with a half field of 46.39 to 24.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 4.1 | 46.39 | 27.59 | 1.87 | 8 | 1 |
| 2 | 31.63 | 5.2 | 34.41 | 15.18 | 1 | 8.87 | 13.41 |
| 3 | 48.5 | 5.88 | 24.07 | 2.76 | 2.8 | 7.06 | 25.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.975 | 1 | 1.90043 / 37.4 | element 1 |
| 2 | 19.088 | 8.42 | air |  |
| 3 | -122.965 | 1 | 1.497 / 81.5 | element 2, asphere |
| 4 | 22.025 | 3.28 | air | asphere |
| 5 | 27.492 | 5 | 1.85025 / 30.1 | element 3 |
| 6 | 75.03 | d6 | air |  |
| 7 | 389.049 | 4 | 1.618 / 63.4 | element 4 |
| 8 | -55.585 | 1 | air |  |
| 9 | 22.126 | 4.47 | 1.6425 / 58.4 | element 5 |
| 10 | -24.638 | 1.21 | 1.804 / 46.5 | element 6 |
| 11 | 185.238 | 4.57 | air |  |
| 12 | infinity | 3.8 | air | stop |
| 13 | 32.366 | 1.5 | 1.90043 / 37.4 | element 7 |
| 14 | 11.698 | 3.32 | 1.59282 / 68.6 | element 8 |
| 15 | -97.476 | 0.15 | air |  |
| 16 | 35.347 | 1.24 | 1.90043 / 37.4 | element 9 |
| 17 | 109.671 | d17 | air |  |
| 18 | 41.899 | 0.8 | 1.62588 / 35.7 | element 10 |
| 19 | 13.676 | d19 | air |  |
| 20 | -195.423 | 3 | 1.5311 / 55.9 | element 11, asphere |
| 21 | -1002.757 | d21 | air | asphere |
| 22 | -71.131 | 6 | 1.84666 / 23.8 | element 12 |
| 23 | -46.818 | 14.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -6.21287E-06 | -3.14036E-09 | 4.98296E-11 |
| 4 | 0 | -1.07881E-05 | -4.82882E-09 | 3.27804E-11 |
| 20 | 0 | -8.73827E-05 | 8.9956E-08 | 8.68479E-10 |
| 21 | 0 | -9.07138E-05 | 3.54526E-08 | -2.60413E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.78 | mm | 0.0591 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.39 deg, position 1 | 18.15 | mm | 0.363 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 31.63 | mm | 0.127 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.78 | mm | 0.0591 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.41 deg, position 2 | 19.86 | mm | 0.397 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.78 | mm | 0.0591 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.07 deg, position 3 | 21.22 | mm | 0.424 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_3` (calculated 14.8409): printed BF is the same rounded design value for
  all positions; the paraxial focus differs from it by about 0.06 mm.
