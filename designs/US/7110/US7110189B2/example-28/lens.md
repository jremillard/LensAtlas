# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-28
- source: US7110189B2
- example: Table 28, photographing lens 280 in text.md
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
| 1 | 6.945 | 2.4 | 1.492 / 57.5 | element 1, asphere |
| 2 | 5.393 | 5 | air |  |
| 3 | infinity | 0.43 | air | stop |
| 4 | 19.726 | 3.38 | 1.492 / 57.5 | element 2 |
| 5 | -7.945 | 3.74 | air | asphere |
| 6 | -13.032 | 1.1 | 1.492 / 57.5 | element 3, asphere |
| 7 | 44.24 | 15.99676 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.90287 | 9.45503E-05 | 3.8744E-06 | -2.23497E-07 | 2.4262E-10 |
| 5 | 0.489654 | 1.0787E-04 | 1.38545E-05 | -6.42605E-07 | 1.52545E-08 |
| 6 | 0 | -1.11225E-04 | -3.69047E-06 | 2.35183E-08 | -2.63644E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 28, photographing lens 280 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index is printed 1.942 for all three lenses. It is taken as 1.492, the resin with the same
  Abbe number 57.5 in all other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
