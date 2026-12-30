# Compact camera lens of three plastic lenses, f/3.4, embodiment 4

- lens: US6980372B1/embodiment-4
- source: US6980372B1
- example: Embodiment 4, table 4 in text.md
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
| 1 | 0.295 | 0.282 | 1.525 / 56.2 | element 1, asphere |
| 2 | 0.724 | 0.0125 | air | asphere |
| 3 | infinity | 0.0104 | air | stop |
| 4 | infinity | 0.0647 | air |  |
| 5 | -0.256 | 0.2297 | 1.525 / 56.2 | element 2, asphere |
| 6 | -0.366 | 0.0209 | air | asphere |
| 7 | 2.636 | 0.2506 | 1.525 / 56.2 | element 3, asphere |
| 8 | 9.313 | 0.0695 | air | asphere |
| 9 | infinity | 0.1044 | 1.5 / 56 | element 4 |
| 10 | infinity | 0.209 | air |  |
| 11 | infinity | 0.0001391879 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1154 | 5.139E-01 | -1.71E+00 | 7.632E+01 | 2.94E+03 |
| 2 | 10.29 | 4.678E+00 | -3.379E+02 | -3.139E+03 | 4.502E+05 |
| 5 | 0.5483 | 6.432E+00 | -6.597E+02 | 6.007E+04 | -2.437E+06 |
| 6 | -0.2113 | 8.971E+00 | -1.252E+00 | 1.048E+02 | -2.112E+03 |
| 7 | 31.34 | 1.331E-01 | -4.695E-01 | 4.197E+00 | -4.096E+01 |
| 8 | 55.7 | -5.629E+00 | 1.633E+01 | -2.746E+01 | 6.04E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4, table 4 in text.md |
| image | image distance | from the last surface | 0 |  | 0.005 | printed | table 4 in text.md |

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
