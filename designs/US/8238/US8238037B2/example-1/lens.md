# Zoom lens, 12 elements, 5.1 to 69.95 mm, f/1.85 to 3.14

- lens: US8238037B2/example-1
- source: US8238037B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 69.95
- f_number: 1.85 to 3.14
- half_field_deg: 30.47 to 2.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image pickup apparatus having zoom lens". It
has 12 elements and 3 aspheric surfaces. The focal length is 5.1 to 69.95 mm at f/1.85 to 3.14, with
a half field of 30.47 to 2.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 1.85 | 30.47 | 1.25 | 23.09 | 2.56 | 6.16 |
| 2 | 23.59 | 2.81 | 7.25 | 19.28 | 4.87 | 4.56 | 11.09 |
| 3 | 69.95 | 3.14 | 2.46 | 28.61 | 1.06 | 14.49 | 2.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.197 | 1.1 | 1.80518 / 25.4 | element 1 |
| 2 | 27.805 | 4.11 | 1.48749 / 70.2 | element 2 |
| 3 | -639.098 | 0.2 | air |  |
| 4 | 26.373 | 2.76 | 1.60311 / 60.6 | element 3 |
| 5 | 87.627 | d5 | air |  |
| 6 | 68.867 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 7.484 | 1.92 | air |  |
| 8 | 48.67 | 0.8 | 1.834 / 37.2 | element 5 |
| 9 | 15.474 | 1.54 | air |  |
| 10 | -21.083 | 0.8 | 1.744 / 44.8 | element 6 |
| 11 | 152.156 | 0.99 | air |  |
| 12 | 23.465 | 1.64 | 1.92286 / 18.9 | element 7 |
| 13 | -89.545 | d13 | air |  |
| 14 | 9.274 | 2.63 | 1.58313 / 59.4 | element 8, asphere |
| 15 | -288.493 | 1.24 | air | asphere |
| 16 | infinity | 3.52 | air | stop |
| 17 | 78.525 | 0.8 | 1.84666 / 23.9 | element 9 |
| 18 | 8.159 | 0.4 | air |  |
| 19 | 11.203 | 1.78 | 1.804 / 46.6 | element 10 |
| 20 | -87.259 | d20 | air |  |
| 21 | 13.924 | 2 | 1.58313 / 59.4 | element 11, asphere |
| 22 | -96.643 | 0.7 | 1.92286 / 18.9 | element 12 |
| 23 | 12233.548 | d23 | air |  |
| 24 | infinity | 2.38 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -0.755754 | 2.19064E-05 | 1.16938E-06 | -1.86853E-08 |
| 15 | -1705.32 | 3.18065E-05 | 9.73064E-07 | -2.70362E-08 |
| 21 | 4.30952 | -2.39083E-04 | -9.53736E-07 | -1.177566E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.36 | mm | 0.0374 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 23.59 | mm | 0.0944 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.29 | mm | 0.0572 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 69.95 | mm | 0.28 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.69 | mm | 0.035 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 of surface 21 is printed as "-1.177566-007", without the E.
