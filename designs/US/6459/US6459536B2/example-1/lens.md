# Zoom lens, 7 elements, 39.33 to 115.8 mm, f/3.8 to 11.18

- lens: US6459536B2/example-1
- source: US6459536B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 115.8
- f_number: 3.8 to 11.18
- half_field_deg: 28.12 to 10.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 7 elements and 2 aspheric surfaces. The focal length is 39.33 to 115.8 mm at
f/3.8 to 11.18, with a half field of 28.12 to 10.54 degrees. The table gives 3 positions.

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
| 1 | 39.33 | 3.8 | 28.12 | 14.16 | 6.995858 |
| 2 | 67.19 | 6.48 | 17.63 | 6.96 | 29.851895 |
| 3 | 115.8 | 11.18 | 10.54 | 2.69 | 69.816769 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 229.62 | 1.3 | 1.7283 / 28.46 | element 1 |
| 2 | 46.52 | 1 | air |  |
| 3 | 28.44 | 2.3 | 1.5254 / 55.78 | element 2, asphere |
| 4 | 30.39 | 7.04 | air |  |
| 5 | 32.03 | 1.02 | 1.7859 / 44.2 | element 3 |
| 6 | 14.71 | 4.72 | 1.5225 / 59.84 | element 4 |
| 7 | -14.71 | 1.2 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -78.84 | 2.52 | 1.5254 / 55.78 | element 5, asphere |
| 10 | -40.65 | 2.98 | air |  |
| 11 | -23.75 | 1.38 | 1.4875 / 70.23 | element 6 |
| 12 | -38.04 | 4.65 | air |  |
| 13 | -12.61 | 1.71 | 1.6968 / 55.53 | element 7 |
| 14 | -50.89 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 6.5028 | -1.1286E-04 | -9.3251E-07 | 3.6782E-09 | -7.382E-11 | 0 |
| 9 | 11.0944 | 3.4281E-05 | 3.3435E-07 | -1.8047E-10 | -1.8363E-11 | 1.2456E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 67.19 | mm | 0.269 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 115.8 | mm | 0.463 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.99 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.83 | mm | 0.119 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.67 | mm | 0.279 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Example 6 of the patent is the same lens with a longer long end: f = 148.37 mm with d8 = 1.4 mm.
