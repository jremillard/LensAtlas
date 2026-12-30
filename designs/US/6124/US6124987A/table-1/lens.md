# Zoom lens, 6 elements, 6.704 mm

- lens: US6124987A/table-1
- source: US6124987A
- example: Table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.704
- f_number: not given
- half_field_deg: 18.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom Lens". It has 6 elements and 3
aspheric surfaces. The focal length is 6.704 mm, with a half field of 18.69 degrees.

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
- Half field: 18.6853 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.61388 | 0.8 | 1.806104 / 40.73 | element 1, asphere |
| 2 | 6.6992 | 3.333658 | air |  |
| 3 | 9.75023 | 1.76665 | 1.844231 / 25.32 | element 2 |
| 4 | 14.25825 | 18.685345 | air |  |
| 5 | 5.52754 | 1.803327 | 1.611211 / 60.58 | element 3 |
| 6 | -90.92692 | 0.2 | air |  |
| 7 | infinity | 1.300343 | air | stop |
| 8 | 7.39258 | 1.382405 | 1.75512 / 45.6 | element 4, asphere |
| 9 | 25.97164 | 0.313509 | air | asphere |
| 10 | -36.86126 | 0.8 | 1.84666 / 23.8 | element 5 |
| 11 | 4.85096 | 4.881037 | air |  |
| 12 | 16.31553 | 1.77475 | 1.606357 / 41.22 | element 6 |
| 13 | -26.28146 | 0.639076 | air |  |
| 14 | infinity | 2.9 | 1.5168 / 64.17 |  |
| 15 | infinity | 0.997402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.001757 | 9.90873E-05 | -2.00869E-07 | 1.40207E-08 |
| 8 | 0.420381 | -1.00168E-03 | -3.28953E-05 | -1.21162E-05 |
| 9 | 0.007376 | 3.76257E-04 | 2.92713E-05 | -1.67233E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.70393627333 | mm | 0.0268 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
