# Zoom lens, 10 elements, 1.64 to 8.17 mm, f/1.6 to 3.5

- lens: US9715092B2/embodiment-9
- source: US9715092B2
- example: Embodiment 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.64 to 8.17
- f_number: 1.6 to 3.5
- half_field_deg: 95 to 28.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 1.64 to 8.17 mm
at f/1.6 to 3.5, with a half field of 95 to 28.42 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1.64 | 1.6 | 95 | 26.49 | 1.5 | 3.39 |
| 2 | 2.74 | 1.9 | 94.94 | 14.07 | 5.63 | 2.92 |
| 3 | 8.17 | 3.5 | 28.42 | 1.5 | 23.45 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.555 | 1.1 | 1.788 / 47.4 | element 1 |
| 2 | 11.384 | 4.43 | air |  |
| 3 | 30.855 | 0.75 | 1.788 / 47.4 | element 2 |
| 4 | 6.896 | 6.97 | air |  |
| 5 | -24.295 | 0.45 | 1.755 / 52.3 | element 3 |
| 6 | 14.538 | 0.14 | air |  |
| 7 | 12.958 | 1.77 | 1.95906 / 17.5 | element 4 |
| 8 | 48.972 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 12.525 | 4.76 | 1.6935 / 53.2 | element 5, asphere |
| 11 | 144.132 | 3.54 | air | asphere |
| 12 | 31.445 | 0.4 | 1.84666 / 23.8 | element 6 |
| 13 | 9.982 | 2.68 | 1.497 / 81.5 | element 7 |
| 14 | -20.051 | 0.15 | air |  |
| 15 | 32.875 | 1.3 | 1.497 / 81.5 | element 8 |
| 16 | -30.642 | d16 | air |  |
| 17 | -29.109 | 0.7 | 1.7725 / 49.6 | element 9 |
| 18 | -128.985 | 1.02 | air |  |
| 19 | 13.103 | 2.08 | 1.497 / 81.5 | element 10 |
| 20 | -41.284 | d20 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.10317 | -3.48328E-05 | -7.57643E-07 | 2.53453E-08 | -2.98498E-10 |
| 11 | 0 | 1.11596E-04 | -2.20679E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.64 | mm | 0.00656 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.21 | mm | 0.0248 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 2.74 | mm | 0.011 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.74 | mm | 0.023 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 8.17 | mm | 0.0327 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.82 | mm | 0.0193 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 28.42 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.4 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 4 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
