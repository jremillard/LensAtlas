# Camera lens, 12 elements, 21.7 mm, f/1.35

- lens: US5920433A/example-7
- source: US5920433A
- example: Numerical Example 7 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.7
- f_number: 1.35
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture telecentric lens".
It has 12 elements and 2 aspheric surfaces. The focal length is 21.7 mm at f/1.35, with a half field
of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.306 | 3.2 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 27.36 | 14.31 | air |  |
| 3 | 61.122 | 2.5 | 1.60311 / 60.7 | element 2 |
| 4 | 26.642 | 15.49 | air |  |
| 5 | 156.115 | 4.98 | 1.834 / 37.2 | element 3 |
| 6 | -191.609 | 3.51 | air |  |
| 7 | 38.331 | 2 | 1.6968 / 55.5 | element 4 |
| 8 | 24.097 | 5.55 | air |  |
| 9 | 30.991 | 3.27 | 1.84666 / 23.8 | element 5 |
| 10 | 40.477 | 12.82 | air |  |
| 11 | -81.437 | 4.56 | 1.834 / 37.2 | element 6 |
| 12 | -35.241 | 16.01 | air |  |
| 13 | -41.023 | 2.5 | 1.84666 / 23.8 | element 7 |
| 14 | 43.793 | 18.5 | 1.6968 / 55.5 | element 8 |
| 15 | -43.88 | 0.2 | air |  |
| 16 | 49.901 | 14.05 | 1.60311 / 60.7 | element 9 |
| 17 | 1849.845 | 0.2 | air |  |
| 18 | 112.604 | 7.01 | 1.60311 / 60.7 | element 10 |
| 19 | 10273.679 | 12.76 | air |  |
| 20 | 48.228 | 10.99 | 1.49171 / 57.4 | element 11, asphere |
| 21 | -129.938 | 4.61 | air |  |
| 22 | -44.538 | 3 | 1.51633 / 64.2 | element 12 |
| 23 | 6774.193 | 9.914682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.83717 | 1.75853E-06 | -6.9705E-10 | 4.47705E-13 |
| 20 | 0.105027 | -2.30976E-06 | 1.58987E-09 | -1.42683E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.7 | mm | 0.0868 | printed | Numerical Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name its place. Surface 11 is taken for drawings: rays traced over the
  whole field are sharpest with it.
- Thickness 8 is printed as 55.5, the same number as the Abbe number beside it. It is taken as 5.55:
  only so does the focal length follow, within 0.03 %, and only so is the picture sharp.
- Projection lens for liquid crystal displays: surface 1 faces the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
