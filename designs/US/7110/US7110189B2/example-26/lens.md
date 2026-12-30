# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-26
- source: US7110189B2
- example: Table 26, photographing lens 260 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 3 aspheric surfaces. The focal length is 26 mm at f/4, with a half
field of 41 degrees.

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
- Half field: 41 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.348 | 2.1 | 1.492 / 57.5 | element 1, asphere |
| 2 | 6.89 | 4.65 | air |  |
| 3 | infinity | 1.15 | air | stop |
| 4 | 21.597 | 3.36 | 1.492 / 57.5 | element 2 |
| 5 | -8.372 | 3.04 | air | asphere |
| 6 | -12.2 | 1.1 | 1.492 / 57.5 | element 3, asphere |
| 7 | 34 | 15.28618 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.976901 | 4.13216E-05 | 6.82838E-06 | -3.55802E-07 | 2.29282E-09 |
| 5 | 0.344559 | 1.88697E-04 | 1.53655E-05 | -6.57532E-07 | 1.19414E-08 |
| 6 | 0 | 6.45237E-05 | 1.44284E-06 | -1.25841E-07 | 7.88178E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 26, photographing lens 260 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
