# Compact camera lens of three plastic lenses, f/3.4, embodiment 2

- lens: US6980372B1/embodiment-2
- source: US6980372B1
- example: Embodiment 2, table 2 in text.md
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
| 1 | 0.3 | 0.2752 | 1.525 / 56.2 | element 1, asphere |
| 2 | 0.748 | 0.015 | air | asphere |
| 3 | infinity | 0.0125 | air | stop |
| 4 | infinity | 0.05 | air |  |
| 5 | -0.315 | 0.2502 | 1.525 / 56.2 | element 2, asphere |
| 6 | -0.483 | 0.0232 | air | asphere |
| 7 | 1.183 | 0.2158 | 1.525 / 56.2 | element 3, asphere |
| 8 | 1.784 | 0.0523 | air | asphere |
| 9 | infinity | 0.116 | 1.5 / 56 | element 4 |
| 10 | infinity | 0.2322 | air |  |
| 11 | infinity | -0.001739865 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.2936 | -7.636E-01 | 1.153E+01 | -3.543E+02 | 5.309E+03 |
| 2 | 9.804 | 4.541E+00 | -1.34E+02 | 4.14E+04 | -9.523E+05 |
| 5 | 0.107 | 2.635E+00 | 6.477E+02 | -3.272E+04 | 5.628E+05 |
| 6 | -0.1867 | 6.981E+00 | 5.846E+01 | -8.195E+02 | 1.463E+03 |
| 7 | -1.931 | -1.458E-01 | 2.76E-01 | 2.766E+01 | -3.098E+01 |
| 8 | -1.517 | -5.334E+00 | 1.586E+01 | -7.114E+01 | 3.705E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2, table 2 in text.md |
| image | image distance | from the last surface | 0 |  | 0.005 | printed | table 2 in text.md |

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
