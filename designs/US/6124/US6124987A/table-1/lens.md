# Zoom lens, 6 elements, 6.7037 to 15.3805 mm, f/3.6 to 4.9

- lens: US6124987A/table-1
- source: US6124987A
- example: Table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 6.7037 to 15.3805
- f_number: 3.6 to 4.9
- half_field_deg: 30.8 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom Lens". It has 6 elements and 3
aspheric surfaces. The focal length is 6.7037 to 15.3805 mm at f/3.6 to 4.9, with a half field of
30.8 to 14.5 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 6.7037 | 3.6 | 30.8 | 18.68535 | 4.88104 | 0.63908 | 0.997395 |
| 2 | infinity | not given | not given | not given | 6.42733 | 4.88104 | 3.57895 | 0.989509 |
| 3 | infinity | 15.3805 | 4.9 | 14.5 | 1.09696 | 4.88104 | 6.5119 | 0.978372 |
| 4 | 500 | not given | not given | not given | 18.68535 | 4.68233 | 0.83634 | 0.997715 |
| 5 | 500 | not given | not given | not given | 6.42733 | 4.52658 | 3.93174 | 0.990504 |
| 6 | 500 | not given | not given | not given | 1.09696 | 4.32696 | 7.0649 | 0.979763 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.61388 | 0.8 | 1.806104 / 40.73 | element 1, asphere |
| 2 | 6.6992 | 3.333658 | air |  |
| 3 | 9.75023 | 1.76665 | 1.844231 / 25.32 | element 2 |
| 4 | 14.25825 | d4 | air |  |
| 5 | 5.52754 | 1.803327 | 1.611211 / 60.58 | element 3 |
| 6 | -90.92692 | 0.2 | air |  |
| 7 | infinity | 1.300343 | air | stop |
| 8 | 7.39258 | 1.382405 | 1.75512 / 45.6 | element 4, asphere |
| 9 | 25.97164 | 0.313509 | air | asphere |
| 10 | -36.86126 | 0.8 | 1.84666 / 23.8 | element 5 |
| 11 | 4.85096 | d11 | air |  |
| 12 | 16.31553 | 1.77475 | 1.606357 / 41.22 | element 6 |
| 13 | -26.28146 | d13 | air |  |
| 14 | infinity | 2.9 | 1.5168 / 64.17 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.001757 | 9.90873E-05 | -2.00869E-07 | 1.40207E-08 |
| 8 | 0.420381 | -1.00168E-03 | -3.28953E-05 | -1.21162E-05 |
| 9 | 0.007376 | 3.76257E-04 | 2.92713E-05 | -1.67233E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7037 | mm | 0.0268 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 15.3805 | mm | 0.0615 | printed | lens table of Table 1 in text.md |
| f_g1 | focal length, front group, surfaces 1 to 4 |  | -17.5727 | mm | 0.141 | printed | lens table of Table 1 in text.md |
| f_g2 | focal length, rear group, surfaces 5 to 13, position 1 | position 1 | 11.8943 | mm | 0.095 | printed | lens table of Table 1 in text.md |
| f_e6 | focal length, element 6, surfaces 12 to 13 |  | 16.7711 | mm | 0.134 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The formula of the aspheres is printed with 1 - K. The numbers only bring the rays together as 1 +
  K, the usual form: K is taken as printed.
- Positions 4 to 6 are the near positions of table 3, for an object 500 mm from the lens.
