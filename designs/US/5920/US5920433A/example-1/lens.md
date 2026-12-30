# Camera lens, 11 elements, 21.3 mm, f/1.5

- lens: US5920433A/example-1
- source: US5920433A
- example: Numerical Example 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.3
- f_number: 1.5
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture telecentric lens".
It has 11 elements and 2 aspheric surfaces. The focal length is 21.3 mm at f/1.5, with a half field
of 40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.655 | 4 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 43.042 | 14.92 | air |  |
| 3 | 36.775 | 2.5 | 1.51633 / 64.1 | element 2 |
| 4 | 19.166 | 26.1 | air |  |
| 5 | -35.84 | 1.8 | 1.51633 / 64.1 | element 3 |
| 6 | 69.116 | 0.56 | air |  |
| 7 | 39.16 | 6.25 | 1.84666 / 23.8 | element 4 |
| 8 | -117.458 | 10.55 | air |  |
| 9 | -240.4 | 4.8 | 1.834 / 37.2 | element 5 |
| 10 | -42.751 | 4.35 | air |  |
| 11 | -24.062 | 2 | 1.84666 / 23.8 | element 6 |
| 12 | 35.614 | 12.7 | 1.6968 / 55.5 | element 7 |
| 13 | -35.618 | 9.85 | air |  |
| 14 | 51.084 | 16.3 | 1.60311 / 60.6 | element 8 |
| 15 | -131.572 | 12.3 | air |  |
| 16 | 65.728 | 13.8 | 1.49171 / 57.4 | element 9, asphere |
| 17 | -53.45 | 2.6 | air |  |
| 18 | -40.268 | 2.5 | 1.51633 / 64.1 | element 10 |
| 19 | -81.745 | 1 | air |  |
| 20 | infinity | 4.9 | 1.49 / 58.6 | element 11 |
| 21 | infinity | 17.39747 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.38524 | 2.62579E-06 | -4.85519E-10 | 3.2677E-14 | 1.27707E-16 |
| 16 | 3.48125 | -5.92511E-06 | 1.90855E-10 | -3.36612E-12 | -3.604E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.3 | mm | 0.0852 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient A4 of surface 1 is printed as 2.62579D-05. It is taken as 2.62579e-06, the size it
  has in all other examples: with the printed value the light from the middle of the picture meets
  five times farther apart.
- Projection lens for liquid crystal displays: surface 1 faces the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
