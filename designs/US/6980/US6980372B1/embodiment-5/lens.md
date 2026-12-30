# Compact camera lens of three plastic lenses, f/3.4, embodiment 5

- lens: US6980372B1/embodiment-5
- source: US6980372B1
- example: Embodiment 5, table 5 in text.md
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
| 1 | 0.299 | 0.2733 | 1.525 / 56.2 | element 1, asphere |
| 2 | 0.748 | 0.0131 | air | asphere |
| 3 | infinity | 0.0109 | air | stop |
| 4 | infinity | 0.0656 | air |  |
| 5 | -0.262 | 0.2186 | 1.525 / 56.2 | element 2, asphere |
| 6 | -0.362 | 0.0219 | air | asphere |
| 7 | 2.626 | 0.2733 | 1.525 / 56.2 | element 3, asphere |
| 8 | 4.922 | 0.0084 | air | asphere |
| 9 | infinity | 0.1271 | 1.5 / 56 | element 4 |
| 10 | infinity | 0.2542 | air |  |
| 11 | infinity | -0.001709256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1493 | 4.282E-01 | 6.175E-01 | -1.305E+01 | 4.431E+03 |
| 2 | 9.585 | 2.922E+00 | -1.409E+02 | 7.79E+03 | -3.274E+05 |
| 5 | 0.4477 | 5.388E+00 | -3.525E+02 | 4.469E+04 | -1.992E+06 |
| 6 | -0.3852 | 9.149E+00 | 3.84E+00 | 7.229E+01 | -2.955E+03 |
| 7 | 27.23 | 4.776E-01 | -2.57E+00 | 6.475E+00 | -3.627E+01 |
| 8 | -149.1 | -5.198E+00 | 1.266E+01 | -6.554E+00 | -9.668E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5, table 5 in text.md |
| image | image distance | from the last surface | 0 |  | 0.005 | printed | table 5 in text.md |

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
