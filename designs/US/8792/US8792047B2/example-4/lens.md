# Zoom lens, 13 elements, 3.91 to 162.78 mm, f/2.87 to 7.07

- lens: US8792047B2/example-4
- source: US8792047B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.91 to 162.78
- f_number: 2.87 to 7.07
- half_field_deg: 40.47 to 1.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 3.91 to 162.78
mm at f/2.87 to 7.07, with a half field of 40.47 to 1.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.91 | 2.87 | 40.47 | 0.8 | 28.91 | 13.91 | 2.4 | 9.35 |
| 2 | 11.88 | 4.93 | 18.06 | 15.61 | 16.47 | 0.5 | 6.85 | 15.29 |
| 3 | 162.78 | 7.07 | 1.36 | 63.97 | 0.61 | 0.31 | 12.92 | 11.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.517 | 1.8 | 1.834 / 37.2 | element 1 |
| 2 | 49.043 | 6 | 1.497 / 81.5 | element 2 |
| 3 | -173.716 | 0.2 | air |  |
| 4 | 41.868 | 3.5 | 1.59282 / 68.6 | element 3 |
| 5 | 126.408 | d5 | air |  |
| 6 | 103.274 | 1 | 1.94 / 36 | element 4 |
| 7 | 8.518 | 3.1 | air |  |
| 8 | 32.657 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 15.173 | 2 | air |  |
| 10 | -53.198 | 0.7 | 1.7725 / 49.6 | element 6 |
| 11 | 32.604 | 0.2 | air |  |
| 12 | 16.861 | 1.8 | 1.92286 / 18.9 | element 7 |
| 13 | 219.777 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.446 | 3.3 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -148.505 | 2 | air | asphere |
| 17 | 23.123 | 1.3 | 1.83481 / 42.7 | element 9 |
| 18 | 6.102 | 2.9 | 1.497 / 81.5 | element 10 |
| 19 | -61.864 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -54.404 | 0.7 | 1.48749 / 70.2 | element 11 |
| 22 | 26.024 | 2 | air |  |
| 23 | 28.146 | 2.3 | 1.83481 / 42.7 | element 12 |
| 24 | -13.313 | 0.6 | 1.84666 / 23.8 | element 13 |
| 25 | -59.884 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.194279 | -2.44163E-06 | 4.95673E-07 | -2.2138E-08 | 5.49114E-10 |
| 16 | 600.981 | 1.28301E-04 | 7.08493E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.91 | mm | 0.0156 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.01 | mm | 0.044 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.47 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.88 | mm | 0.0475 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.95 | mm | 0.0678 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.06 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 162.78 | mm | 0.651 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.49 | mm | 0.0814 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.36 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.87827): the printed height is that without distortion.
