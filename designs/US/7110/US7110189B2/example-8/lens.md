# Camera lens, 3 elements, 26 mm, f/3.5

- lens: US7110189B2/example-8
- source: US7110189B2
- example: Table 8, photographing lens 80 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 3.5
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 2 aspheric surfaces. The focal length is 26 mm at f/3.5, with a half
field of 40.7 degrees.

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
| 1 | 10.426 | 3.21 | 1.609 / 57.8 | element 1, asphere |
| 2 | 10.575 | 1.14 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | infinity | 1.76 | air |  |
| 5 | 47.653 | 3.95 | 1.62 / 60.3 | element 2 |
| 6 | -10.336 | 5 | air |  |
| 7 | -8.977 | 1.8 | 1.669 / 55.4 | element 3, asphere |
| 8 | -45.038 | 11.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.093206 | -1.65775E-04 | 1.83648E-07 | -1.43813E-07 | 7.08387E-10 |
| 7 | -0.3234 | -1.29004E-04 | 2.96978E-06 | -6.18974E-08 | 4.03007E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 8, photographing lens 80 in text.md |
| bf | paraxial focus from the last surface |  | 11.4 | mm | 0.5 | printed | Table 8, photographing lens 80 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
