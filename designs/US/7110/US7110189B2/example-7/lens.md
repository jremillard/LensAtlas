# Camera lens, 3 elements, 26 mm, f/4.03

- lens: US7110189B2/example-7
- source: US7110189B2
- example: Table 7, photographing lens 70 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4.03
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 2 aspheric surfaces. The focal length is 26 mm at f/4.03, with a
half field of 40.7 degrees.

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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.518 | 2.52 | 1.492 / 57.5 | element 1, asphere |
| 2 | 42.215 | 0.637 | air |  |
| 3 | infinity | 4.86 | air | stop |
| 4 | -48.048 | 4.5 | 1.764 / 40.3 | element 2 |
| 5 | -13 | 4.137 | air |  |
| 6 | -7.307 | 1.7 | 1.585 / 29.9 | element 3, asphere |
| 7 | -14.901 | 12.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.609001 | -8.0153E-05 | 1.04281E-05 | -7.88464E-07 | 2.08308E-08 |
| 6 | -0.207416 | -1.23676E-04 | 5.69937E-06 | -1.246E-07 | 1.1888E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 7, photographing lens 70 in text.md |
| bf | paraxial focus from the last surface |  | 12.11 | mm | 0.5 | printed | Table 7, photographing lens 70 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
