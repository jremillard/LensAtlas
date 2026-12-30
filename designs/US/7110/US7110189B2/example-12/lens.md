# Camera lens, 3 elements, 26 mm, f/4.03

- lens: US7110189B2/example-12
- source: US7110189B2
- example: Table 12, photographing lens 120 in text.md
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
| 1 | 9.446 | 2.7 | 1.492 / 57.5 | element 1, asphere |
| 2 | 10.084 | 1.04 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | infinity | 2.09 | air |  |
| 5 | 62.442 | 3.81 | 1.62 / 60.3 | element 2 |
| 6 | -10.254 | 4.91 | air |  |
| 7 | -8.216 | 1.2 | 1.492 / 57.5 | element 3, asphere |
| 8 | -135.131 | 12.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.004061 | -2.38741E-04 | 1.2938E-06 | -3.36871E-07 | 3.2343E-09 |
| 7 | -0.373953 | -1.34928E-04 | 2.70725E-06 | -6.20857E-08 | 4.44408E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 12, photographing lens 120 in text.md |
| bf | paraxial focus from the last surface |  | 12.38 | mm | 0.5 | printed | Table 12, photographing lens 120 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
