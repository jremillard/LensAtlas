# Camera lens, 3 elements, 26 mm, f/4.02

- lens: US7110189B2/example-9
- source: US7110189B2
- example: Table 9, photographing lens 90 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4.02
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 2 aspheric surfaces. The focal length is 26 mm at f/4.02, with a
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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.478 | 3.42 | 1.492 / 57.5 | element 1, asphere |
| 2 | 11.071 | 0.92 | air |  |
| 3 | infinity | 2.59 | air | stop |
| 4 | 56.655 | 4.07 | 1.62 / 60.3 | element 2 |
| 5 | -10.907 | 4.25 | air |  |
| 6 | -10.824 | 1.6 | 1.492 / 57.5 | element 3, asphere |
| 7 | infinity | 13.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.486214 | -1.29856E-04 | 8.99834E-07 | -2.26706E-07 | 2.90362E-09 |
| 6 | -0.751095 | -1.90684E-04 | 1.88847E-06 | -4.32194E-08 | 2.55912E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 9, photographing lens 90 in text.md |
| bf | paraxial focus from the last surface |  | 13.34 | mm | 0.5 | printed | Table 9, photographing lens 90 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
