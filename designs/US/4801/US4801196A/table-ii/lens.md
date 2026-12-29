# Wide angle projection television lens, 59.3 mm F/1.13, table II

- lens: US4801196A/table-ii
- source: US4801196A
- example: Table II, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.3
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
| 1 | 166.904 | 6.243 | 1.491/57.2 | asphere |
| 2 | 75.237 | 77.259 | air | asphere |
| 3 | 46.372 | 25.035 | 1.491/57.2 | asphere |
| 4 | -595.864 | 0.2 | air | asphere |
| 5 | 96.866 | 21.064 | 1.491/57.2 | asphere |
| 6 | -210.113 | 37.481 | air | asphere |
| 7 | -56.167 | 2 | 1.491/57.2 | asphere |
| 8 | infinity | 9.249457 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.052E-08 | -4.349E-11 | -1.139E-14 | 2.233E-18 | 8.935E-22 | -1.971E-25 |
| 2 | 0.01 | 4.766E-07 | -1.859E-10 | 1.535E-13 | -2.795E-17 | -6.048E-21 | 4.819E-24 |
| 3 | -1 | 3.95E-07 | 6.432E-11 | 1.77E-13 | -5.371E-17 | 5.561E-21 | 1.286E-24 |
| 4 | 0 | 4.004E-07 | 1.123E-10 | -4.412E-14 | -1.053E-16 | 4.884E-21 | 9.48E-24 |
| 5 | 0 | 2.393E-07 | 1.915E-10 | -2.083E-14 | -9.563E-17 | -7.131E-20 | -3.804E-23 |
| 6 | 0 | 1.034E-06 | 7.964E-10 | 1.682E-13 | -3.099E-16 | -2.5E-19 | 1.14E-22 |
| 7 | -0.1 | -1.547E-05 | 7.389E-09 | -5.424E-12 | -1.575E-15 | -1.023E-17 | 6.243E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.3 | mm | 0.6 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 3 is printed as -.10. It is -1.00, as in the similar lenses I and
  IV: with it the best fitting sphere has a radius of 51.9 (printed 51.4, with -0.10 it is 45.9) and
  the rays meet within 0.1.
- Conic constants: in the text of the patent the row K has fewer numbers than columns, so it does
  not say which surface each number belongs to. They were assigned with the tables I-A to VIII-A,
  which print the radius of the best fitting sphere of every aspheric surface. Values of 0.01 hardly
  change anything.
- Focal length: the table gives 59.81 with the printed index at the d line, 0.8 to 0.9 % more than
  the printed 59.3. The difference is the same in all eight lenses. Most of it goes away with the
  index of acrylic in green light (1.494), so the printed value is probably for the green picture
  tube. The tolerance is widened for this.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent a
  liquid and the face plate of the tube follow, which are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
