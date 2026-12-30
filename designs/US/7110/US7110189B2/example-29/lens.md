# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-29
- source: US7110189B2
- example: Table 29, photographing lens 290 in text.md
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
| 1 | 6.948 | 2.4 | 1.492 / 57.5 | element 1, asphere |
| 2 | 4.8 | 5 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 19.625 | 3.23 | 1.492 / 57.5 | element 2 |
| 5 | -7.796 | 4.12 | air | asphere |
| 6 | -14.938 | 1.1 | 1.492 / 57.5 | element 3, asphere |
| 7 | 66.651 | 17.5094 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.894414 | 9.62921E-05 | 4.79008E-06 | -2.58861E-07 | 1.58814E-10 |
| 5 | 0.782518 | 4.04754E-05 | 1.74561E-05 | -8.48157E-07 | 2.90057E-08 |
| 6 | 0 | -3.10442E-04 | -1.8412E-06 | -9.61226E-08 | -1.67866E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 29, photographing lens 290 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
