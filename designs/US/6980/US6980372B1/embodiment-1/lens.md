# Compact camera lens of three plastic lenses, f/3.4, embodiment 1

- lens: US6980372B1/embodiment-1
- source: US6980372B1
- example: Embodiment 1, table 1 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Satoshi Do and Milestone Co., Ltd. from the patent "Imaging lens". It has 4
elements and 6 aspheric surfaces. The focal length is 1 mm at f/3.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.296 | 0.2704 | 1.525 / 56.2 | element 1, asphere |
| 2 | 0.72 | 0.0148 | air | asphere |
| 3 | infinity | 0.0123 | air | stop |
| 4 | infinity | 0.0492 | air |  |
| 5 | -0.31 | 0.2459 | 1.525 / 56.2 | element 2, asphere |
| 6 | -0.446 | 0.0369 | air | asphere |
| 7 | 1.416 | 0.2007 | 1.525 / 56.2 | element 3, asphere |
| 8 | 1.808 | 0.0608 | air | asphere |
| 9 | infinity | 0.114 | 1.5 / 56 | element 4 |
| 10 | infinity | 0.228 | air |  |
| 11 | infinity | -0.0008691042 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.3005 | -8.64E-01 | 1.398E+01 | -3.892E+02 | 5.465E+03 |
| 2 | 9.062 | 4.608E+00 | -1.552E+02 | 4.615E+04 | -1.069E+06 |
| 5 | 0.1593 | 2.511E+00 | 6.815E+02 | -3.653E+04 | 6.896E+05 |
| 6 | -0.2442 | 7.378E+00 | 6.553E+01 | -9.128E+02 | 1.577E+03 |
| 7 | -1.211 | -1.24E-01 | 5.397E-01 | 3.175E+01 | -3.943E+01 |
| 8 | -2.361 | -5.596E+00 | 1.749E+01 | -7.991E+01 | 4.312E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1, table 1 in text.md |
| image | image distance | from the last surface | 0 |  | 0.005 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1.
- Surfaces 3 and 4 are the two flat faces of the aperture diaphragm.
- In the text the aspheric terms of surfaces 5 and 6 stand one row too high (in the rows of surfaces
  4 and 5). They were moved: the patent says that surfaces 3 and 4 are flat and that both faces of
  the second lens are aspheric, and with the move the rays at full aperture meet about 50 times
  better.
- The table was read by an AI from the text of the patent and traced before it was taken.
