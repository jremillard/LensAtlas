# Zoom lens, 6 elements, 39.1 to 87 mm, f/4.64 to 8.28

- lens: US5850312A/example-2
- source: US5850312A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 87
- f_number: 4.64 to 8.28
- half_field_deg: 28.4 to 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit zoom lens". It has 6 elements
and 3 aspheric surfaces. The focal length is 39.1 to 87 mm at f/4.64 to 8.28, with a half field of
28.4 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.64 | 28.4 | 3.11 | 15.61 | 9.277393 |
| 2 | 59.1 | 6.15 | 19.9 | 3.16 | 7.98 | 29.663546 |
| 3 | 87 | 8.28 | 13.9 | 7.51 | 3.21 | 57.964103 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.471 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 137.49 | d2 | air |  |
| 3 | 37.749 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 36.679 | 1.42 | air |  |
| 5 | -119.576 | 9.02 | 1.6727 / 32.1 | element 3 |
| 6 | 25.855 | 3.83 | 1.62041 / 60.27 | element 4 |
| 7 | -15.328 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -30.172 | 4.1 | 1.62004 / 36.25 | element 5 |
| 10 | -15.345 | 3.29 | air |  |
| 11 | -11.327 | 1.8 | 1.6968 / 55.52 | element 6, asphere |
| 12 | -142.902 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.7463E-07 | 7.2872E-08 | -3.6425E-10 | 0 |
| 3 | 6.1963 | -9.9201E-05 | -1.0089E-06 | 5.3956E-09 | -6.4608E-11 |
| 11 | -2.7719 | -2.0403E-04 | 8.1619E-07 | -4.3485E-09 | 9.5073E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 59.1 | mm | 0.236 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.28 | mm | 0.05 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.66 | mm | 0.119 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.96 | mm | 0.232 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
