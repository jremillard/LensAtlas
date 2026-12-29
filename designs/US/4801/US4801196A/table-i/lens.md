# Wide angle projection television lens, 58.5 mm F/1.13, table I

- lens: US4801196A/table-i
- source: US4801196A
- example: Table I, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.5
- f_number: 1.13
- wavelength_um: 0.5876
- reading: AI

## Description

A fast wide lens for a television that throws the picture of a small tube on a large screen, by U.S.
Precision Lens. It has four lenses, all or nearly all of acrylic, and almost every surface is
aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The terms D to I of the patent are A4 to A14.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.55 | 6.243 | 1.491/57.2 | asphere |
| 2 | 75.17 | 71.758 | air | asphere |
| 3 | 45.74 | 25.035 | 1.491/57.2 | asphere |
| 4 | -421.862 | 0.239 | air | asphere |
| 5 | 293.042 | 21.064 | 1.491/57.2 | asphere |
| 6 | -75.674 | 40.198 | air | asphere |
| 7 | -43.319 | 2 | 1.491/57.2 | asphere |
| 8 | infinity | 9.359394 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.457E-07 | -2.538E-12 | 4.302E-15 | 6.243E-18 | 1.216E-21 | -5.961E-25 |
| 2 | 0.01 | 5.279E-07 | 1.122E-11 | 1.713E-13 | -3.523E-17 | -7.186E-22 | 1.922E-23 |
| 3 | -1 | 2.673E-07 | 5.103E-11 | 1.719E-13 | -7.333E-17 | -1.611E-20 | -1.231E-23 |
| 4 | 0 | 8.443E-07 | 3.302E-10 | 1.383E-14 | -9.837E-17 | -6.026E-22 | 2.859E-24 |
| 5 | 0.01 | -4.808E-07 | -1.189E-10 | 2.669E-14 | 3.719E-17 | 5.881E-21 | -3.622E-24 |
| 6 | 0 | 3.266E-07 | 2.25E-11 | -2.428E-14 | -5.035E-18 | -7.435E-22 | -1.628E-24 |
| 7 | -1 | -9.782E-06 | 4.308E-10 | -5.173E-12 | 7.128E-15 | -2.507E-18 | -8.975E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.5 | mm | 0.6 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Conic constants: in the text of the patent the row K has fewer numbers than columns, so it does
  not say which surface each number belongs to. They were assigned with the tables I-A to VIII-A,
  which print the radius of the best fitting sphere of every aspheric surface. Values of 0.01 hardly
  change anything.
- Focal length: the table gives 59.0 with the printed index at the d line, 0.8 to 0.9 % more than
  the printed 58.5. The difference is the same in all eight lenses. Most of it goes away with the
  index of acrylic in green light (1.494), so the printed value is probably for the green picture
  tube. The tolerance is widened for this.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent a
  liquid and the face plate of the tube follow, which are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
