# Wide angle projection television lens, 59.9 mm F/1.16, table VIII

- lens: US4801196A/table-viii
- source: US4801196A
- example: Table VIII, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.9
- f_number: 1.16
- wavelength_um: 0.5876
- reading: AI

## Description

A fast wide lens for a television that throws the picture of a small tube on a large screen, by U.S.
Precision Lens. It has five lenses, all or nearly all of acrylic, and almost every surface is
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
| 1 | 127.931 | 6.3 | 1.491/57.2 | asphere |
| 2 | 57.092 | 34.09 | air | asphere |
| 3 | 222.5 | 7.6 | 1.491/57.2 | asphere |
| 4 | -106.51 | 18.447 | air | asphere |
| 5 | 475.181 | 19.797 | 1.517/64.2 |  |
| 6 | -61.926 | 0.26 | air |  |
| 7 | 104.647 | 11 | 1.491/57.2 | asphere |
| 8 | -922.486 | 39.155 | air | asphere |
| 9 | -49.326 | 2 | 1.491/57.2 | asphere |
| 10 | infinity | 9.599921 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.61E-07 | 6.142E-10 | -6.622E-14 | -1.393E-17 | -2.43E-21 | 1.563E-24 |
| 2 | 0.01 | -2.06E-07 | 4.789E-10 | 7.782E-13 | -3.658E-17 | -2.609E-19 | 1.876E-22 |
| 3 | -0.1 | -3.027E-06 | -1.45E-09 | 9.528E-13 | 9.204E-16 | 3.834E-19 | -6.338E-22 |
| 4 | -0.1 | -1.253E-06 | -1.931E-10 | 1.797E-13 | 9.855E-16 | 2.385E-19 | -4.361E-22 |
| 7 | 0.01 | 1.513E-06 | 1.125E-09 | 4.918E-14 | 1.133E-16 | 3.723E-19 | -1.457E-22 |
| 8 | 0 | 1.17E-06 | 3.626E-10 | 5.665E-13 | 1.747E-16 | 5.614E-20 | -2.52E-22 |
| 9 | -1 | -9.168E-06 | 7.186E-09 | -2.363E-11 | 1.905E-14 | 2.074E-18 | -9.613E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.9 | mm | 0.6 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints -0.6142E-09 for the term E of surface 1. It is positive: only then the
  best fitting sphere of this surface has the radius 116.8 that Table VIII-A prints.
- Conic constants: in the text of the patent the row K has fewer numbers than columns, so it does
  not say which surface each number belongs to. They were assigned with the tables I-A to VIII-A,
  which print the radius of the best fitting sphere of every aspheric surface. Values of 0.01 hardly
  change anything.
- Focal length: the table gives 60.39 with the printed index at the d line, 0.8 to 0.9 % more than
  the printed 59.9. The difference is the same in all eight lenses. Most of it goes away with the
  index of acrylic in green light (1.494), so the printed value is probably for the green picture
  tube. The tolerance is widened for this.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent a
  liquid and the face plate of the tube follow, which are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
