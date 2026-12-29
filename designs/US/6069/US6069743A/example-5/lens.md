# Zoom lens, 9 elements, 5 to 29.98 mm, f/2.8 to 3.16

- lens: US6069743A/example-5
- source: US6069743A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 29.98
- f_number: 2.8 to 3.16
- half_field_deg: 32.44 to 5.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 5 to 29.98 mm at f/2.8 to 3.16, with a half field of 32.44 to
5.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.8 | 32.44 | 1 | 16.078 | 3.108 | 5.136 | 5.328 | 2.000154 |
| 2 | 12.22 | 3 | 13.74 | 9.218 | 7.86 | 2.01 | 4.621 | 6.921 | 2.016123 |
| 3 | 29.98 | 3.16 | 5.675 | 15.078 | 2 | 1 | 5.801 | 6.771 | 2.019732 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.461 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 28.944 | 5.7 | 1.7 / 48.08 | element 2 |
| 3 | -174.426 | 0.15 | air |  |
| 4 | 22.21669 | 0 | 1001 / -3.45 | diffractive layer, asphere |
| 5 | 22.21689 | 3.6 | 1.72916 / 54.68 | element 3 |
| 6 | 67.268 | d6 | air |  |
| 7 | 53.855 | 0.9 | 1.72916 / 54.68 | element 4 |
| 8 | 8.6 | 3.6 | air |  |
| 9 | -22.077 | 0.9 | 1.72916 / 54.68 | element 5 |
| 10 | 7.546 | 0.9 | air |  |
| 11 | 9.06 | 2.5 | 1.84666 / 23.78 | element 6 |
| 12 | 29.6 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 11.075 | 2.5 | 1.48749 / 70.23 | element 7, asphere |
| 15 | -74.788 | d15 | air |  |
| 16 | 17.999 | 0.9 | 1.84666 / 23.78 | element 8 |
| 17 | 7.015 | 3.3 | 1.72916 / 54.68 | element 9 |
| 18 | -21.293 | d18 | air | asphere |
| 19 | infinity | 2 | 1.54771 / 62.84 |  |
| 20 | infinity | 1 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.35466E-10 | -4.935E-13 | -7.16209E-16 | 0 |
| 14 | 0 | -2.4491E-04 | 2.5908E-05 | -4.1631E-06 | 2.4381E-07 |
| 18 | 0 | 1.3331E-04 | 1.0955E-06 | -1.2837E-07 | 4.1802E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12.22 | mm | 0.0489 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 29.98 | mm | 0.12 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.02 | mm | 0.00808 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.02 | mm | 0.00808 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent describes the diffractive surface as a thin layer with the index 1001 and the Abbe
  number -3.45, whose two faces have nearly the same radius. The layer is in the table as printed.
