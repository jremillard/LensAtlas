# Miniature camera lens, 6 elements, 1.137 mm

- lens: US11360285B2/table-1
- source: US11360285B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.137
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and camera module". It has 6 elements and 6 aspheric surfaces. The focal length is 1.137 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.570 | 0.75 | 1.7725 / 49.62 | element 1 |
| 2 | 2.781 | 1.554 | air |  |
| 3 | 16.822 | 0.417 | 1.5348 / 55.71 | element 2, asphere |
| 4 | 1.758 | 1.376 | air | asphere |
| 5 | -6.329 | 2.2 | 1.6142 / 25.59 | element 3, asphere |
| 6 | -2.604 | 0.816 | air | asphere |
| 7 | infinity | 0.515 | air | stop |
| 8 | 5.806 | 1.126 | 1.6201 / 63.48 | element 4 |
| 9 | -2.826 | 0.194 | air |  |
| 10 | -3.637 | 0.4 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 3.229 | 0.11 | air | asphere |
| 12 | 2.702 | 1.439 | 1.5441 / 56.09 | element 6 |
| 13 | -2.707 | 0.1 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 15 | infinity | 2.109 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.776E-03 | -3.1E-04 | -1.7E-05 | 0 |
| 4 | 0 | 8.257E-03 | 5.68E-04 | 9.65E-04 | 0 |
| 5 | 0 | -1.791E-02 | -7E-04 | 0 | 0 |
| 6 | 0 | 4.021E-03 | 6.87E-04 | 0 | 0 |
| 10 | 0 | 2.334E-02 | -2.677E-02 | 5.554E-03 | 4E-04 |
| 11 | 0 | -4.8E-03 | -2.16E-03 | 5.1E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.137 | mm | 0.00455 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The rays do not meet well (about 0.05 mm on the axis at 70 percent of F/2, 0.1 mm off the axis).
  The patent prints terms for surfaces 3 to 6, 10 and 11 only. In the other examples the last lens
  is aspheric too, so terms of surfaces 12 and 13 seem to be missing in the table.
