# Camera lens, 3 elements, 26 mm, f/4.03

- lens: US7110189B2/example-22
- source: US7110189B2
- example: Table 22, photographing lens 220 in text.md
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
| 1 | 8.467 | 2.16 | 1.492 / 57.5 | element 1, asphere |
| 2 | 9.984 | 1.59 | air |  |
| 3 | infinity | 3 | air | stop |
| 4 | 32.769 | 4.71 | 1.492 / 57.5 | element 2 |
| 5 | -8.301 | 3.74 | air | asphere |
| 6 | -7.585 | 1.7 | 1.492 / 57.5 | element 3, asphere |
| 7 | 510.664 | 12.01543 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.01337 | -2.25363E-04 | 4.76856E-06 | -4.86722E-07 | 5.65252E-09 |
| 5 | 0 | 2.54474E-04 | 9.46543E-07 | 3.10749E-08 | 0 |
| 6 | -1.14036 | -1.01397E-04 | 3.1276E-06 | -8.63365E-08 | 5.98031E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 22, photographing lens 220 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
