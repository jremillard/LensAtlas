# Camera lens, 7 elements, 28.8 mm, f/2.88

- lens: US5760973A/example-3
- source: US5760973A
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.8
- f_number: 2.88
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Compact wide-angle lens system". It has 7
elements and one aspheric surface. The focal length is 28.8 mm at f/2.88, with a half field of 36.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.144 | 1.01 | 1.56019 / 44 | element 1 |
| 2 | 71.703 | 0.1 | air |  |
| 3 | 13.622 | 3.1 | 1.78195 / 42.4 | element 2 |
| 4 | -13.524 | 1.2 | 1.84666 / 23.8 | element 3 |
| 5 | -39.852 | 1.06 | air |  |
| 6 | infinity | 2.12 | air | stop |
| 7 | -11.682 | 0.8 | 1.48749 / 70.4 | element 4 |
| 8 | 25.478 | 4.8 | 1.834 / 37.3 | element 5 |
| 9 | -7.529 | 0.8 | 1.74616 / 27.1 | element 6 |
| 10 | -21.181 | 2.51 | air |  |
| 11 | -10.086 | 1 | 1.65182 / 32.5 | element 7, asphere |
| 12 | -18.682 | 18.047876 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.7178 | -6.3549E-05 | 2.4889E-06 | -8.9139E-08 | 1.0759E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
