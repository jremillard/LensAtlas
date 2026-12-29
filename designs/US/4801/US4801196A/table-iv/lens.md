# Wide angle projection television lens, 58.6 mm F/1.16, table IV

- lens: US4801196A/table-iv
- source: US4801196A
- example: Table IV, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.6
- f_number: 1.16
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
| 1 | 146.93 | 6.243 | 1.491/57.2 | asphere |
| 2 | 56.741 | 64.829 | air | asphere |
| 3 | 47.617 | 25.035 | 1.492/57.2 | asphere |
| 4 | -624.122 | 0.239 | air | asphere |
| 5 | 208.956 | 21.064 | 1.491/57.2 | asphere |
| 6 | -70.14 | 42.611 | air | asphere |
| 7 | -42.446 | 2 | 1.491/57.2 | asphere |
| 8 | 779.24 | 9.702958 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.026E-07 | -9.636E-11 | 5.512E-15 | 1.553E-17 | 2.891E-21 | -2.098E-24 |
| 2 | 0.01 | 3.737E-07 | -1.449E-10 | 3.349E-13 | -8.879E-17 | -2.552E-20 | 8.072E-23 |
| 3 | -1 | 2.045E-07 | -1.423E-10 | 9.892E-14 | -6.524E-17 | -3.702E-21 | -8.153E-24 |
| 4 | 0.02 | 7.369E-07 | 5.642E-11 | 9.767E-15 | -8.64E-17 | 2.879E-21 | 2.691E-24 |
| 5 | 0.01 | -4.905E-07 | 7.089E-11 | 1.758E-14 | 2.095E-17 | 5.11E-22 | -4.245E-24 |
| 6 | 0 | 6.019E-07 | 1.516E-10 | -4.171E-14 | -7.276E-18 | -7.367E-23 | -2.058E-24 |
| 7 | -1 | -1.063E-05 | -1.062E-09 | -4.329E-12 | 9.379E-15 | -2.215E-18 | -7.526E-21 |
| 8 | 0 | -1.784E-06 | 7.768E-10 | -1.799E-14 | -3.822E-17 | -2.425E-21 | 2.987E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.6 | mm | 0.6 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints 66.243 for the thickness of the first lens. It is 6.243, as in the
  other lenses of the patent: with it the focal length is 59.0, else 67.7.
- Conic constants: in the text of the patent the row K has fewer numbers than columns, so it does
  not say which surface each number belongs to. They were assigned with the tables I-A to VIII-A,
  which print the radius of the best fitting sphere of every aspheric surface. Values of 0.01 hardly
  change anything.
- Focal length: the table gives 59.01 with the printed index at the d line, 0.8 to 0.9 % more than
  the printed 58.6. The difference is the same in all eight lenses. Most of it goes away with the
  index of acrylic in green light (1.494), so the printed value is probably for the green picture
  tube. The tolerance is widened for this.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent a
  liquid and the face plate of the tube follow, which are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
