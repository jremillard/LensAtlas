# Wide angle projection television lens, 59.9 mm F/1.16, table VII

- lens: US4801196A/table-vii
- source: US4801196A
- example: Table VII, in text.md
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
| 1 | 127.389 | 6.243 | 1.491/57.2 | asphere |
| 2 | 56.948 | 34.042 | air | asphere |
| 3 | 224.18 | 7 | 1.491/57.2 | asphere |
| 4 | -106.944 | 17.452 | air | asphere |
| 5 | 429.048 | 21.5 | 1.491/57.2 | asphere |
| 6 | -59.651 | 0.217 | air |  |
| 7 | 103.738 | 10.992 | 1.491/57.2 | asphere |
| 8 | -798.572 | 39.23 | air | asphere |
| 9 | -49.054 | 2 | 1.491/57.2 | asphere |
| 10 | infinity | 9.494043 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.256E-07 | 5.85E-10 | -7.773E-14 | -1.671E-17 | -2.267E-21 | 2.325E-24 |
| 2 | 0.01 | -1.008E-07 | 3.756E-10 | 7.565E-13 | -2.12E-17 | -2.762E-19 | 1.459E-22 |
| 3 | -0.1 | -2.997E-06 | -1.534E-09 | 9.141E-13 | 9.078E-16 | 3.723E-19 | -6.479E-22 |
| 4 | -0.1 | -1.214E-06 | -2.125E-10 | 1.425E-13 | 9.688E-16 | 2.489E-19 | -4.171E-22 |
| 5 | 0 | 3.188E-08 | -8.748E-12 | 1.001E-15 | 8.191E-18 | 2.566E-21 | -2.504E-24 |
| 7 | 0.01 | 1.588E-06 | 1.207E-09 | 6.269E-14 | 1.102E-16 | 3.738E-19 | -1.257E-22 |
| 8 | 0 | 1.361E-06 | 3.639E-10 | 6.304E-13 | 2.434E-16 | 5.628E-20 | -2.897E-22 |
| 9 | -1 | -9.237E-06 | 7.308E-09 | -2.337E-11 | 1.918E-14 | 1.947E-18 | -9.905E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.9 | mm | 0.6 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Conic constants: in the text of the patent the row K has fewer numbers than columns, so it does
  not say which surface each number belongs to. They were assigned with the tables I-A to VIII-A,
  which print the radius of the best fitting sphere of every aspheric surface. Values of 0.01 hardly
  change anything.
- Focal length: the table gives 60.44 with the printed index at the d line, 0.8 to 0.9 % more than
  the printed 59.9. The difference is the same in all eight lenses. Most of it goes away with the
  index of acrylic in green light (1.494), so the printed value is probably for the green picture
  tube. The tolerance is widened for this.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent a
  liquid and the face plate of the tube follow, which are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
