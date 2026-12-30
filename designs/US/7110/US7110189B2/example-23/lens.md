# Camera lens, 3 elements, 26 mm, f/4.03

- lens: US7110189B2/example-23
- source: US7110189B2
- example: Table 23, photographing lens 230 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4.03
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 3 aspheric surfaces. The focal length is 26 mm at f/4.03, with a
half field of 41 degrees.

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
| 1 | 7.416 | 2.25 | 1.492 / 57.5 | element 1, asphere |
| 2 | 7.999 | 2.17 | air |  |
| 3 | infinity | 3 | air | stop |
| 4 | infinity | 2.93 | 1.492 / 57.5 | element 2 |
| 5 | -8.381 | 4.8 | air | asphere |
| 6 | -18.574 | 1.7 | 1.492 / 57.5 | element 3, asphere |
| 7 | 35.969 | 12.67852 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.137298 | -1.81546E-04 | 3.13616E-06 | -3.2668E-07 | 1.76654E-10 |
| 5 | -0.447648 | 2.19958E-04 | -3.88999E-08 | 3.44795E-08 | -5.24999E-10 |
| 6 | -1.04407 | 2.04183E-04 | 6.64471E-07 | -2.16711E-08 | 1.16418E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 23, photographing lens 230 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
