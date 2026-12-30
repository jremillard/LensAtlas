# Camera lens, 6 elements, 36.77 mm, f/3.6

- lens: US4830474A/example-9
- source: US4830474A
- example: Example 9 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.77
- f_number: 3.6
- half_field_deg: 30.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system". It
has 6 elements and 1 aspheric surface. The focal length is 36.77 mm at f/3.6, with a half field of
30.45 degrees.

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
- Half field: 30.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.23 | 2.48 | 1.7725 / 49.6 | element 1 |
| 2 | 78.71 | 0.89 | air |  |
| 3 | -49.21 | 1.32 | 1.62004 / 36.3 | element 2 |
| 4 | 23.47 | 1.74 | air |  |
| 5 | -72.98 | 3.56 | 1.7725 / 49.6 | element 3 |
| 6 | -25.46 | 1.77 | air |  |
| 7 | infinity | 2.4 | air | stop |
| 8 | 21.92 | 2.1 | 1.834 / 37.2 | element 4 |
| 9 | -92.5 | 1.47 | air |  |
| 10 | -25.32 | 1.43 | 1.71736 / 29.5 | element 5, asphere |
| 11 | 24.99 | 1.58 | air |  |
| 12 | -23.41 | 3.66 | 1.6935 / 50.3 | element 6 |
| 13 | -12.89 | 27.85149 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 10 | 0 | -3.013E-03 | -2.207E-05 | 4.169E-07 | 2.947E-09 | -1.751E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.77 | mm | 0.147 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names surface 9 as the asphere. With the coefficients there the focal length is 29.7
  instead of 36.77. On surface 10 the printed focal length and the printed ratio f2/f1 = 0.697
  follow, and real rays focus over the field.
- The patent prints f_1 = 82.20 for the front lens; the table and the printed ratio f1/F = 2.18 give
  80.1.
- Surfaces 1 to 6 are the master lens, which also works alone (longer focal length, f/5.6). The
  other surfaces are the auxiliary lens behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
