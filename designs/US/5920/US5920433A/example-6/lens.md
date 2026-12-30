# Camera lens, 9 elements, 21.7 mm, f/1.7

- lens: US5920433A/example-6
- source: US5920433A
- example: Numerical Example 6 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.7
- f_number: 1.7
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture telecentric lens".
It has 9 elements and 2 aspheric surfaces. The focal length is 21.7 mm at f/1.7, with a half field
of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.844 | 3.2 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 29.088 | 21.3 | air |  |
| 3 | 58.534 | 2 | 1.60311 / 60.7 | element 2 |
| 4 | 24.639 | 22.55 | air |  |
| 5 | 59.014 | 3.87 | 1.84666 / 23.8 | element 3 |
| 6 | 187.002 | 18.14 | air |  |
| 7 | -282.406 | 4.81 | 1.834 / 37.2 | element 4 |
| 8 | -45.582 | 12.42 | air |  |
| 9 | -27.721 | 2.5 | 1.84666 / 23.8 | element 5 |
| 10 | 63.534 | 14.29 | 1.6968 / 55.5 | element 6 |
| 11 | -36.486 | 0.7 | air |  |
| 12 | 47.441 | 14.28 | 1.60311 / 60.7 | element 7 |
| 13 | -184.453 | 17.5 | air |  |
| 14 | 47.738 | 9.53 | 1.49171 / 57.4 | element 8, asphere |
| 15 | -82.383 | 3.96 | air |  |
| 16 | -38.379 | 2.5 | 1.51633 / 64.2 | element 9 |
| 17 | -55191.055 | 13.24035 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.49476 | 2.33769E-06 | -7.44088E-10 | 5.77423E-13 |
| 14 | -1.6047 | -1.82688E-06 | 2.13164E-10 | -2.75644E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.7 | mm | 0.35 | printed | Numerical Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name its place. Surface 9 is taken for drawings: rays traced over the
  whole field are sharpest with it.
- The table gives a focal length of 21.39, not 21.7. The values in Table 1 of the patent hold for
  the second lens unit and the distances, so one number in the front lenses is probably misprinted,
  perhaps radius 1 (82.3 would fit). This is not proven, and the printed values are kept.
- The first coefficient of surface 1 is printed as "2.33769 - 06" and read as 2.33769e-06.
- Projection lens for liquid crystal displays: surface 1 faces the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
