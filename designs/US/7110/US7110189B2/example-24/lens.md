# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-24
- source: US7110189B2
- example: Table 24, photographing lens 240 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 3 aspheric surfaces. The focal length is 26 mm at f/4, with a half
field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.721 | 1.6 | 1.492 / 57.5 | element 1, asphere |
| 2 | 14.434 | 1.62 | air |  |
| 3 | infinity | 3.09 | air | stop |
| 4 | 29.024 | 3.95 | 1.492 / 57.5 | element 2, asphere |
| 5 | -9.123 | 4.14 | air |  |
| 6 | -6.561 | 1.6 | 1.492 / 57.5 | element 3, asphere |
| 7 | -50.976 | 12.37628 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.469505 | -1.6295E-04 | -3.3173E-06 | -3.3109E-08 | -6.7807E-10 |
| 4 | -4.575959 | 2.2192E-05 | 1.936E-06 | -3.6932E-08 | 3.5578E-10 |
| 6 | -0.336228 | -1.7623E-04 | -2.5179E-06 | 1.072E-07 | -3.211E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 24, photographing lens 240 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 (C) of surface 6 is printed as -1.0720 x 10^-7; the positive sign is used: with it the light
  spot is 11 micrometers on the axis and 29 at 10 mm height, with the printed sign 200 at 10 mm and
  670 at 15 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
