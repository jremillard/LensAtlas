# Wide-angle lens, 7 elements, 4.03 mm, f/2.8

- lens: US11675153B2/table-11
- source: US11675153B2
- example: Table 11, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2.8
- half_field_deg: 66.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Lens assembly". It has 7 elements and 2
aspheric surfaces. The focal length is 4.03 mm at f/2.8, with a half field of 66.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.69 | 1.88 | 1.73 / 54.67 | element 1 |
| 2 | 4.58 | 2.99 | air |  |
| 3 | -85.96 | 0.55 | 1.5 / 81.61 | element 2 |
| 4 | 4.88 | 1.18 | air |  |
| 5 | 32.5 | 3.5 | 2 / 25.458 | element 3 |
| 6 | -18.84 | 1.66 | air |  |
| 7 | infinity | 1.04 | air | stop |
| 8 | -69.37 | 2.64 | 1.6 / 65.44 | element 4 |
| 9 | -2.8 | 0.55 | 1.7 / 30.13 | element 5 |
| 10 | -6.91 | 0.1 | air |  |
| 11 | 13.16 | 2.67 | 1.5 / 81.61 | element 6 |
| 12 | -8.06 | 1.09 | air |  |
| 13 | infinity | 0.21 | 1.523 / 54.52 |  |
| 14 | infinity | 2.84 | air |  |
| 15 | -40.34 | 2.51 | 1.805 / 40.65 | element 7, asphere |
| 16 | -146.6 | 2.4 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 15 | 99 | -1.86E-03 | -1.05E-04 | 2.82E-05 | -5.11E-06 | 4.61E-07 | -2.14E-08 | 3.99E-10 |
| 16 | -99 | -1.15E-03 | -1.26E-05 | 1.12E-06 | -1.77E-07 | 1.14E-08 | -3.51E-10 | 4.11E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | lens table of Table 11 in text.md |
| ih | image height of the chief ray, magnitude | 66.5 deg | 5.15 | mm | 0.103 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
