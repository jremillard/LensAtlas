# Zoom lens, 6 elements, 5.14 to 16.06 mm, f/2.87 to 5.25

- lens: US8351128B2/example-4
- source: US8351128B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.14 to 16.06
- f_number: 2.87 to 5.25
- half_field_deg: 33.29 to 13.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus using
the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.14 to 16.06 mm at f/2.87
to 5.25, with a half field of 33.29 to 13.56 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.87 | 33.29 | 13.14 | 4.38 | 3.64 |
| 2 | 12.42 | 4.45 | 17.32 | 3.47 | 12.09 | 3.35 |
| 3 | 19.7 | 6.1 | 11.13 | 0.88 | 19.38 | 3.39 |
| 4 | 8.79 | 3.67 | 23.79 | 6.37 | 8.45 | 3.34 |
| 5 | 16.06 | 5.25 | 13.56 | 1.88 | 15.74 | 3.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.057 | 1.25 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 4.772 | 1.63 | air | asphere |
| 3 | 7.282 | 1.9 | 1.92286 / 18.9 | element 2 |
| 4 | 11.104 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.009 | 1.7 | 1.84954 / 40.1 | element 3, asphere |
| 7 | 15.418 | 0.5 | 1.80809 / 22.8 | element 4 |
| 8 | 3.345 | 0.68 | air |  |
| 9 | 9.832 | 1.05 | 1.7725 / 49.6 | element 5 |
| 10 | -25.356 | 0.15 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | 40.803 | 1.4 | 1.60311 / 60.6 | element 6 |
| 13 | -23.082 | d13 | air |  |
| 14 | infinity | 1 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -100.455 | -2.87034E-04 | 1.09221E-05 | -1.0933E-07 | 2.18836E-10 |
| 2 | -2.90456 | 1.50884E-03 | -1.55942E-05 | 7.48056E-07 | 3.24702E-09 |
| 6 | -0.899595 | 1.17592E-03 | 1.59749E-05 | 4.25349E-06 | -2.13506E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.29 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.51 | mm | 0.018 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.32 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 19.7 | mm | 0.0788 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.55 | mm | 0.0182 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.13 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 8.79 | mm | 0.0352 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 23.79 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 16.06 | mm | 0.0642 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.52 | mm | 0.0181 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 13.56 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.9462), `ih_2` (calculated 3.77273), `ih_4` (calculated
  3.65671): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 4.52163): paraxial focus of the printed spaces is 4.52
  against printed BF 4.55.
