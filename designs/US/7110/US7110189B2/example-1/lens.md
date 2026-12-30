# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-1
- source: US7110189B2
- example: Table 1, photographing lens 10 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 2 aspheric surfaces. The focal length is 26 mm at f/4, with a half
field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.937 | 3 | 1.492 / 57.5 | element 1, asphere |
| 2 | 149.578 | 2.97 | air |  |
| 3 | infinity | 3.53 | air | stop |
| 4 | -67.608 | 5.5 | 1.807 / 35.5 | element 2 |
| 5 | -10.858 | 2.25 | air |  |
| 6 | -7.307 | 2.51 | 1.585 / 29.9 | element 3, asphere |
| 7 | -26.581 | 12.93 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.779536 | -9.48019E-05 | 9.9631E-07 | -1.93949E-08 | 1.46781E-10 |
| 6 | -1.237599 | -7.3778E-05 | 5.14361E-06 | -1.24331E-07 | 1.52522E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 1, photographing lens 10 in text.md |
| bf | paraxial focus from the last surface |  | 12.93 | mm | 0.5 | printed | Table 1, photographing lens 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
