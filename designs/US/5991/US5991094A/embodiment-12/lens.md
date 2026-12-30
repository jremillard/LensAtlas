# Camera lens, 3 elements, 36 to 58.5 mm, f/5.8 to 9.12

- lens: US5991094A/embodiment-12
- source: US5991094A
- example: TABLE 16 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 58.5
- f_number: 5.8 to 9.12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 3 elements and 4 aspheric surfaces. The focal length is 36 to 58.5 mm at f/5.8 to 9.12. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d7 |
|---|---|---|---|---|
| 1 | 36 | 5.8 | 17.317 | 10.58634 |
| 2 | 45.9 | 6.87 | 13.612 | 20.58829 |
| 3 | 58.5 | 9.12 | 10.71 | 33.31859 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.719 | 1.95 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 22.058 | 3.4 | air | asphere |
| 3 | 88.706 | 2.9 | 1.48749 / 70.44 | element 2 |
| 4 | -10.24 | 0.92 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -9.639 | 0.9 | 1.51178 / 69.07 | element 3, asphere |
| 7 | -40.333 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.8194E-04 | 2.5659E-06 | -7.7243E-08 | 1.1717E-10 | 5.2725E-11 | -2.6407E-12 |
| 2 | 0 | -3.9105E-04 | 3.3311E-06 | 3.7167E-08 | -4.8424E-10 | -1.0505E-10 | 0 |
| 6 | 0 | 3.5183E-04 | -1.3159E-05 | 6.32E-07 | -1.3491E-08 | 1.2801E-10 | -4.111E-13 |
| 7 | 0 | 1.3547E-04 | -2.8511E-07 | -3.7787E-09 | -7.0867E-11 | 9.0548E-13 | -2.0558E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.06 | printed | TABLE 16 in text.md |
| f_2 | focal length | position 2 | 45.9 | mm | 0.06 | printed | TABLE 16 in text.md |
| f_3 | focal length | position 3 | 58.5 | mm | 0.06 | printed | TABLE 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
