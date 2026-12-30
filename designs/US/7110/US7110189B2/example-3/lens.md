# Camera lens, 3 elements, 26 mm, f/4.03

- lens: US7110189B2/example-3
- source: US7110189B2
- example: Table 3, photographing lens 30 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4.03
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 2 aspheric surfaces. The focal length is 26 mm at f/4.03, with a
half field of 40.5 degrees.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.342 | 3 | 1.492 / 57.5 | element 1, asphere |
| 2 | 45.196 | 0.63 | air |  |
| 3 | infinity | 4.87 | air | stop |
| 4 | -48.863 | 3.99 | 1.804 / 39.6 | element 2 |
| 5 | -11.144 | 2.84 | air |  |
| 6 | -7.307 | 2.3 | 1.585 / 29.9 | element 3, asphere |
| 7 | -20.408 | 13.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.683425 | -8.50081E-05 | 6.67624E-06 | -4.39182E-07 | 1.07957E-08 |
| 6 | -0.174991 | -1.08487E-04 | 6.27563E-06 | -1.52762E-07 | 1.73901E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 3, photographing lens 30 in text.md |
| bf | paraxial focus from the last surface |  | 13.54 | mm | 0.5 | printed | Table 3, photographing lens 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
