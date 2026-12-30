# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-21
- source: US7110189B2
- example: Table 21, photographing lens 210 in text.md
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
| 1 | 7.504 | 3.65 | 1.492 / 57.5 | element 1, asphere |
| 2 | 6.679 | 1.33 | air |  |
| 3 | infinity | 0.42 | air | stop |
| 4 | 33.398 | 7.56 | 1.492 / 57.5 | element 2 |
| 5 | -5.339 | 2.04 | air | asphere |
| 6 | -7.062 | 2 | 1.492 / 57.5 | element 3, asphere |
| 7 | 39.001 | 13.4509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.54641 | -5.59191E-05 | 2.82869E-06 | -2.95206E-07 | 2.76936E-09 |
| 5 | -0.73833 | 1.01408E-03 | -8.43128E-06 | -7.39282E-08 | -1.84385E-10 |
| 6 | -0.3841 | 1.67494E-03 | -2.14893E-05 | 2.09229E-07 | -7.42296E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 21, photographing lens 210 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
