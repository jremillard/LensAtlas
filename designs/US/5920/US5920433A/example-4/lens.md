# Camera lens, 11 elements, 22.98 mm, f/1.3

- lens: US5920433A/example-4
- source: US5920433A
- example: Numerical Example 4 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.98
- f_number: 1.3
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture telecentric lens".
It has 11 elements and 2 aspheric surfaces. The focal length is 22.98 mm at f/1.3, with a half field
of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.54 | 3.2 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 25.268 | 24.24 | air |  |
| 3 | 31.382 | 2 | 1.51633 / 64.2 | element 2 |
| 4 | 22.388 | 10.11 | air |  |
| 5 | -86.009 | 2 | 1.60311 / 60.7 | element 3 |
| 6 | 336.619 | 5.25 | air |  |
| 7 | 48.817 | 6.43 | 1.84666 / 23.8 | element 4 |
| 8 | -999.799 | 10.08 | air |  |
| 9 | -103.7 | 5.51 | 1.834 / 37.2 | element 5 |
| 10 | -41.59 | 9.99 | air |  |
| 11 | -26.867 | 2.5 | 1.84666 / 23.8 | element 6 |
| 12 | 47.4 | 17.92 | 1.6968 / 55.5 | element 7 |
| 13 | -45.053 | 0.21 | air |  |
| 14 | 60.6 | 15.62 | 1.60311 / 60.7 | element 8 |
| 15 | -270.988 | 1.54 | air |  |
| 16 | 137.314 | 8.95 | 1.60311 / 60.7 | element 9 |
| 17 | -211.88 | 13.67 | air |  |
| 18 | 150.57 | 9.05 | 1.49171 / 57.4 | element 10, asphere |
| 19 | -56.877 | 2.9 | air |  |
| 20 | -41.499 | 2.5 | 1.51633 / 64.2 | element 11 |
| 21 | -68.599 | 22.32084 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.80344 | 2.93679E-06 | -8.25623E-10 | 3.22479E-13 | -3.01715E-17 |
| 18 | -33.5166 | -4.13775E-06 | -1.35342E-09 | 1.94824E-13 | -2.08866E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.98 | mm | 0.0919 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name its place. Surface 10 is taken for drawings: rays traced over the
  whole field are sharpest with it.
- The focal length is printed as 22.0. The table gives 22.98, and the values in Table 1 of the
  patent (such as 0.163 for the focal length divided by that of the second lens unit) follow only
  with 22.98. So the printed focal length is a misprint.
- Projection lens for liquid crystal displays: surface 1 faces the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
