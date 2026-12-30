# Camera lens, 3 elements, 15 mm, f/3.5

- lens: US7110189B2/example-11
- source: US7110189B2
- example: Table 11, photographing lens 110 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 3.5
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 2 aspheric surfaces. The focal length is 15 mm at f/3.5, with a half
field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.123 | 1.44 | 1.492 / 57.5 | element 1, asphere |
| 2 | 5.98 | 0.94 | air |  |
| 3 | infinity | 1.2 | air | stop |
| 4 | 20.032 | 2.69 | 1.603 / 60.7 | element 2 |
| 5 | -5.166 | 1.42 | air |  |
| 6 | -3.924 | 1.2 | 1.492 / 57.5 | element 3, asphere |
| 7 | -184.399 | 0.1 | air |  |
| 8 | infinity | 2 | 1.516 / 64.2 | plate |
| 9 | infinity | 6.574717 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.710506 | -3.29454E-04 | -3.83906E-05 | -5.63134E-06 | 3.45353E-08 |
| 6 | -0.23321 | -8.01799E-04 | 1.0956E-04 | -1.34086E-05 | 5.87336E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | Table 11, photographing lens 110 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
