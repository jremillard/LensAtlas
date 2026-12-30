# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-27
- source: US7110189B2
- example: Table 27, photographing lens 270 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 3 aspheric surfaces. The focal length is 26 mm at f/4, with a half
field of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.14 | 2.28 | 1.492 / 57.5 | element 1, asphere |
| 2 | 5.824 | 5 | air |  |
| 3 | infinity | 0.64 | air | stop |
| 4 | 19.399 | 3.17 | 1.492 / 57.5 | element 2 |
| 5 | -8.165 | 3.74 | air | asphere |
| 6 | -12.023 | 1.1 | 1.492 / 57.5 | element 3, asphere |
| 7 | 43.786 | 15.54005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.939621 | 8.25796E-05 | 2.72063E-06 | -2.2629E-07 | 1.14055E-10 |
| 5 | 0.249646 | 7.78997E-05 | 1.18821E-05 | -5.98474E-07 | 1.09171E-08 |
| 6 | 0 | -6.09265E-05 | -4.81542E-06 | 8.15443E-08 | -3.6179E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 27, photographing lens 270 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A10 (D) of surface 5 is printed as -1.09171 x 10^-8; the positive sign is used, as in the related
  examples 26 and 28: the light spot on the axis falls from 62 to 16 micrometers, at 14 mm height
  from 490 to 75.
- The table was read by an AI from the text of the patent and traced before it was taken.
