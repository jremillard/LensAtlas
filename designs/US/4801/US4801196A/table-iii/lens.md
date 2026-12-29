# Wide angle projection television lens, 60.4 mm F/1.3, table III

- lens: US4801196A/table-iii
- source: US4801196A
- example: Table III, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.4
- f_number: 1.3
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
| 1 | 246.76 | 6.243 | 1.491/57.2 | asphere |
| 2 | 92.505 | 67.852 | air | asphere |
| 3 | 222.727 | 25.035 | 1.491/57.2 | asphere |
| 4 | -61.535 | 0.016 | air | asphere |
| 5 | 79.276 | 21.064 | 1.491/57.2 | asphere |
| 6 | -1551.181 | 47.784 | air | asphere |
| 7 | -134.5 | 2 | 1.491/57.2 | asphere |
| 8 | infinity | 9.125276 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.934E-07 | 1.373E-10 | 1.155E-13 | 3.658E-17 | -1.159E-21 | -6.584E-24 |
| 2 | 0.01 | 1.331E-06 | 5.398E-10 | 2.896E-13 | -4.713E-17 | 1.012E-19 | 2.241E-22 |
| 3 | 0 | -1.406E-06 | -1.483E-10 | 2.898E-13 | 5.695E-16 | 4.875E-19 | -3.747E-22 |
| 4 | -1 | -1.758E-07 | -7.773E-11 | 1.598E-13 | 2.485E-16 | 1.691E-19 | 6.309E-23 |
| 5 | -1 | 7.76E-07 | 3.204E-10 | -1.895E-13 | -2.684E-16 | -1.408E-19 | 1.588E-22 |
| 6 | 0 | -4.956E-07 | -4.122E-10 | -1.718E-13 | -6.347E-16 | 5.225E-19 | -7.378E-23 |
| 7 | -1 | -6.589E-06 | -8.723E-10 | -7.774E-12 | 5.907E-15 | -1.019E-18 | -3.378E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.4 | mm | 0.6 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Conic constants: in the text of the patent the row K has fewer numbers than columns, so it does
  not say which surface each number belongs to. They were assigned with the tables I-A to VIII-A,
  which print the radius of the best fitting sphere of every aspheric surface. Values of 0.01 hardly
  change anything.
- Focal length: the table gives 60.86 with the printed index at the d line, 0.8 to 0.9 % more than
  the printed 60.4. The difference is the same in all eight lenses. Most of it goes away with the
  index of acrylic in green light (1.494), so the printed value is probably for the green picture
  tube. The tolerance is widened for this.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent a
  liquid and the face plate of the tube follow, which are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
