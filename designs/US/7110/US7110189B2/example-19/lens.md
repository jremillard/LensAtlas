# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-19
- source: US7110189B2
- example: Table 19, photographing lens 190 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 3 aspheric surfaces. The focal length is 26 mm at f/4, with a half
field of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.403 | 1.58 | 1.492 / 57.5 | element 1, asphere |
| 2 | 13.121 | 1.64 | air |  |
| 3 | infinity | 2.86 | air | stop |
| 4 | 33.585 | 3.57 | 1.492 / 57.5 | element 2 |
| 5 | -9.762 | 4.55 | air | asphere |
| 6 | -7.552 | 1.8 | 1.492 / 57.5 | element 3 |
| 7 | -39.671 | 12.84006 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.2864 | -1.8592E-04 | -5.1408E-07 | -2.3526E-07 | 3.1365E-09 |
| 5 | 0.51976 | 3.8014E-05 | 8.4662E-07 | -1.0219E-08 | 2.9832E-10 |
| 7 | 10.38337 | 1.2059E-04 | -1.3401E-06 | 1.2102E-08 | -3.9493E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 19, photographing lens 190 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
