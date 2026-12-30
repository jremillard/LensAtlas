# Camera lens, 3 elements, 5 mm, f/2.8

- lens: US7061695B2/example-6
- source: US7061695B2
- example: Table 6 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Three element optical system". It has 3
elements and 5 aspheric surfaces. The focal length is 5 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.372571 | 1.1998 | 1.53 / 55.9 | stop, asphere |
| 2 | 2.521081 | 0.2651 | air | asphere |
| 3 | infinity | 0.6574 | air |  |
| 4 | -1.180721 | 0.8072 | 1.59 / 30.8 | element 2 |
| 5 | -1.900876 | 0.0979 | air | asphere |
| 6 | 4.776188 | 1.5097 | 1.53 / 55.9 | element 3, asphere |
| 7 | -100.073 | 0.9695 | air | asphere |
| 8 | infinity | 0.406 | 1.517 / 64.2 | plate |
| 9 | infinity | 0.025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1488323 | 0 | 0 | 0 | 0 |
| 2 | 5.720166 | 7.911972E-02 | -3.086844E-01 | 8.912385E-01 | -6.8632905E-01 |
| 5 | 0 | 9.450507E-03 | 8.5824134E-05 | 6.8959484E-04 | 5.4915085E-04 |
| 6 | -5.744951 | 1.0169544E-03 | -2.9482389E-04 | 7.074586E-05 | -2.3252482E-05 |
| 7 | 0 | 4.427226E-03 | -2.1136467E-03 | 2.1423077E-04 | -2.4599791E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 0.025 | mm | 0.05 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the focal length only as "about 5 mm".
- The table was read by an AI from the text of the patent and traced before it was taken.
