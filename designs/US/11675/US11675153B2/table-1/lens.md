# Wide-angle lens, 8 elements, 3.64 mm, f/2.72

- lens: US11675153B2/table-1
- source: US11675153B2
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.72
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Lens assembly". It has 8 elements and 4
aspheric surfaces. The focal length is 3.64 mm at f/2.72, with a half field of 69 degrees.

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
- Half field: 69.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.27 | 0.8 | 1.73 / 54.67 | element 1 |
| 2 | 5.59 | 2.71 | air |  |
| 3 | -199.1 | 0.8 | 1.67 / 54.78 | element 2, asphere |
| 4 | 4.9 | 1.78 | air | asphere |
| 5 | 8.73 | 2.29 | 2 / 29.13 | element 3 |
| 6 | infinity | 0.72 | air |  |
| 7 | -7.37 | 3 | 1.5 / 81.61 | element 4 |
| 8 | -10.29 | 0.81 | air |  |
| 9 | infinity | 0.54 | air | stop |
| 10 | 10.44 | 2.36 | 1.6 / 65.46 | element 5 |
| 11 | -3.88 | 0.5 | 1.72 / 29.51 | element 6 |
| 12 | -17.9 | 0.1 | air |  |
| 13 | 8.21 | 2.3 | 1.5 / 81.61 | element 7 |
| 14 | -10.33 | 2.88 | air |  |
| 15 | -30.34 | 2.53 | 1.81 / 40.65 | element 8, asphere |
| 16 | -79.04 | 0.1 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.14 |  |
| 18 | infinity | 0.78 | air |  |
| 19 | infinity | 0.5 | 1.52 / 54.49 |  |
| 20 | infinity | 0.83 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 46.7 | 0.0105 | -0.00174 | 0.000215 | -1.96e-05 | 1.24e-06 | -5.33e-08 | 1.47e-09 | -2.33e-11 | 1.62e-13 |
| 4 | 0.46 | 0.0104 | -0.00158 | 1.66e-05 | 4.14e-05 | -9.56e-06 | 1.1e-06 | -7.24e-08 | 2.61e-09 | -4e-11 |
| 15 | 22.85 | -0.00445 | -4.74e-05 | -6.13e-05 | 1.37e-05 | -1.64e-06 | 9.67e-08 | -2.16e-09 |  |  |
| 16 | -15.93 | -0.000341 | -0.000231 | 1.61e-05 | -7.73e-07 | 1.78e-08 | -2.04e-11 | -3.7e-12 |  |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.033 | printed | lens table of Table 1 in text.md |
| ih | image height of the chief ray, magnitude | 69.0 deg | 5.15 | mm | 0.103 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 3.669 mm and the patent prints 3.64. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
