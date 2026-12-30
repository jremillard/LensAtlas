# Zoom lens, 6 elements, 39.1 to 86.7 mm, f/3.74 to 8.24

- lens: US5850312A/example-7
- source: US5850312A
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 86.7
- f_number: 3.74 to 8.24
- half_field_deg: 28.5 to 13.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit zoom lens". It has 6 elements
and 3 aspheric surfaces. The focal length is 39.1 to 86.7 mm at f/3.74 to 8.24, with a half field of
28.5 to 13.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.74 | 28.5 | 0.86 | 15.57 | 9.406009 |
| 2 | 58.8 | 5.61 | 20.05 | 0.85 | 7.81 | 29.204569 |
| 3 | 86.7 | 8.24 | 13.95 | 0.5 | 2.86 | 57.260238 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.374 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 34.027 | 3.19 | air |  |
| 3 | -24.873 | 2 | 1.49241 / 57.66 | element 2 |
| 4 | -24.772 | d4 | air | asphere |
| 5 | -146.704 | 4.12 | 1.80518 / 25.43 | element 3 |
| 6 | 51.193 | 5.13 | 1.6583 / 57.33 | element 4 |
| 7 | -16.594 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -44.43 | 3.9 | 1.62606 / 39.21 | element 5 |
| 10 | -19.324 | 4 | air |  |
| 11 | -13.162 | 1.8 | 1.6968 / 55.52 | element 6, asphere |
| 12 | 342.768 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.5291 | -5.3535E-05 | -3.6823E-07 | 1.8007E-09 | -3.922E-11 |
| 4 | 0 | 1.6946E-05 | 4.4124E-07 | -1.0783E-08 | 1.1085E-10 |
| 11 | -1.3296 | -3.9311E-05 | -7.6313E-08 | 1.1467E-09 | -7.5329E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 58.8 | mm | 0.235 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 86.7 | mm | 0.347 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.41 | mm | 0.05 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.21 | mm | 0.117 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.26 | mm | 0.229 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The list of surface 1 prints A6 twice. The second one is A8.
