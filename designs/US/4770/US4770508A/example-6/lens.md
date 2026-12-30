# Camera lens, 5 elements, 142.74 mm, f/5.14

- lens: US4770508A/example-6
- source: US4770508A
- example: Numerical Example 6 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 142.74
- f_number: 5.14
- half_field_deg: 24.04
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon with a two-lens converter that swings in behind it and makes the focal length
about 1.5 times as long. The converter has one aspheric surface. It has 5 elements in all. The focal
length is 142.74 mm at f/5.14.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.04 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.75 | 10.45 | 1.7725 / 49.6 | element 1 |
| 2 | 95.84 | 2.53 | air |  |
| 3 | -163.49 | 2.94 | 1.69895 / 30.1 | element 2 |
| 4 | 30.22 | 5.68 | air |  |
| 5 | 137.11 | 5.21 | 1.8061 / 40.9 | element 3 |
| 6 | -74.98 | 3.53 | air |  |
| 7 | infinity | 5.89 | air | stop |
| 8 | -546.63 | 6.54 | 1.5927 / 35.3 | element 4 |
| 9 | -38.36 | 2.65 | air |  |
| 10 | -34.99 | 3.53 | 1.841 / 43.2 | element 5 |
| 11 | -229.11 | 85.81441 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.765E-07 | -9.791E-10 | -5.048E-13 | 6.717E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 142.74 | mm | 0.571 | printed | Numerical Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 7 are camera lens 2 of the patent with its diaphragm, the last four the converter.
- Aspheric terms A, B, C, D, E are those of the powers 2, 4, 6, 8, 10; A is 0. The aspheric
  departure at the marginal ray that the patent prints (Table 1) follows from them.
- The table was read by an AI from the text of the patent and traced before it was taken.
