# Camera lens, 10 elements, 22.8 mm, f/1.5

- lens: US5920433A/example-2
- source: US5920433A
- example: Numerical Example 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.8
- f_number: 1.5
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture telecentric lens".
It has 10 elements and 2 aspheric surfaces. The focal length is 22.8 mm at f/1.5, with a half field
of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.829 | 3.2 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 29.808 | 19.26 | air |  |
| 3 | 35.284 | 2 | 1.51633 / 64.2 | element 2 |
| 4 | 20.805 | 13.31 | air |  |
| 5 | -78.541 | 2 | 1.60311 / 60.7 | element 3 |
| 6 | 311.087 | 7.1 | air |  |
| 7 | 47.391 | 5.65 | 1.84666 / 23.8 | element 4 |
| 8 | -629.939 | 11.95 | air |  |
| 9 | -163.558 | 4.52 | 1.834 / 37.2 | element 5 |
| 10 | -44.398 | 8.55 | air |  |
| 11 | -26.656 | 2.5 | 1.84666 / 23.8 | element 6 |
| 12 | 41.606 | 14.83 | 1.6968 / 55.5 | element 7 |
| 13 | -39.384 | 10 | air |  |
| 14 | 51.558 | 16.78 | 1.60311 / 60.7 | element 8 |
| 15 | -163.385 | 15.4 | air |  |
| 16 | 64.745 | 11.62 | 1.49171 / 57.4 | element 9, asphere |
| 17 | -58.805 | 2.85 | air |  |
| 18 | -41.53 | 2.5 | 1.51633 / 64.2 | element 10 |
| 19 | -101.21 | 20.07438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.26228 | 2.85154E-06 | -8.77607E-10 | 4.09913E-13 | -7.20761E-17 |
| 16 | 0.164084 | -4.66136E-06 | 8.37664E-11 | -3.683E-12 | 2.39132E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.8 | mm | 0.0912 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name its place. Surface 10 is taken for drawings: rays traced over the
  whole field are sharpest with it.
- Radius 1 is printed as 158.829. It is taken as 118.829: only so does the focal length follow (3.5
  % off as printed). The values of the conditions in Table 1 hold for the rest of the table with the
  printed focal length.
- Projection lens for liquid crystal displays: surface 1 faces the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
