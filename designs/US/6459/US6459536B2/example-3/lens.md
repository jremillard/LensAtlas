# Zoom lens, 7 elements, 39.33 to 115.83 mm, f/3.81 to 11.22

- lens: US6459536B2/example-3
- source: US6459536B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 115.83
- f_number: 3.81 to 11.22
- half_field_deg: 14.06 to 5.265
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 7 elements and 2 aspheric surfaces. The focal length is 39.33 to 115.83 mm
at f/3.81 to 11.22, with a half field of 14.06 to 5.265 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.33 | 3.81 | 14.06 | 14.49 | 7.020741 |
| 2 | 67.56 | 6.54 | 8.752 | 6.66 | 30.67339 |
| 3 | 115.83 | 11.22 | 5.265 | 2.11 | 71.250841 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30 | 1.3 | 1.6668 / 33.05 | element 1 |
| 2 | -69.52 | 1.2 | air |  |
| 3 | 81.83 | 2.3 | 1.5842 / 30.49 | element 2, asphere |
| 4 | 136.38 | 5.61 | air |  |
| 5 | 31.24 | 1.04 | 1.834 / 37.16 | element 3 |
| 6 | 16 | 4.57 | 1.5182 / 58.9 | element 4 |
| 7 | -15.92 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -90.3 | 2.52 | 1.5842 / 30.49 | element 5, asphere |
| 10 | -50.33 | 3.85 | air |  |
| 11 | -90.16 | 1.38 | 1.6516 / 58.55 | element 6 |
| 12 | -403.64 | 4.45 | air |  |
| 13 | -14.12 | 1.67 | 1.7292 / 54.68 | element 7 |
| 14 | -67.39 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 7.5594 | -5.6772E-05 | -5.287E-07 | 7.1209E-09 | -8.5759E-11 | 0 |
| 9 | 8.3394 | 1.7453E-05 | 9.9323E-08 | -2.4666E-10 | 3.4004E-11 | -3.6578E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 67.56 | mm | 0.27 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 115.83 | mm | 0.463 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.99 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.59 | mm | 0.122 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.95 | mm | 0.284 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Example 7 of the patent is the same lens with a longer long end: f = 144.50 mm with d8 = 0.85 mm.
- **Doubtful values:** a ray tracer gives another value than this: `bf_3` (calculated 71.2508). The
  focal length there is 0.35 % longer than printed too.
