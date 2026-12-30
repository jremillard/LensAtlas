# Camera lens, 3 elements, 25 mm, f/4

- lens: US7110189B2/example-16
- source: US7110189B2
- example: Table 16, photographing lens 160 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 4
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 3 aspheric surfaces. The focal length is 25 mm at f/4, with a half
field of 42 degrees.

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
- Half field: 42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.462 | 2.41 | 1.492 / 57.5 | element 1 |
| 2 | 8.067 | 2.71 | air | asphere |
| 3 | infinity | 2.29 | air | stop |
| 4 | 68.231 | 4.25 | 1.492 / 57.5 | element 2 |
| 5 | -6.326 | 2.86 | air | asphere |
| 6 | -8.514 | 1.6 | 1.492 / 57.5 | element 3, asphere |
| 7 | 40.825 | 12.79653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.54248 | 3.05867E-04 | 1.69311E-06 | -5.7716E-08 | 4.54106E-08 |
| 5 | -0.28132 | 6.15839E-04 | 6.33051E-06 | -1.18394E-07 | 2.61302E-09 |
| 6 | -0.05598 | 7.51297E-04 | 1.12307E-06 | -9.11494E-08 | 1.20825E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | Table 16, photographing lens 160 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
