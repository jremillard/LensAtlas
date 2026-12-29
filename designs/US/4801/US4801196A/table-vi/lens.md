# Wide angle projection television lens, 59.1 mm F/1.16, table VI

- lens: US4801196A/table-vi
- source: US4801196A
- example: Table VI, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.1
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
| 1 | 642.408 | 12.755 | 1.491/57.2 | asphere |
| 2 | -139.861 | 0.1 | air | asphere |
| 3 | 1192.621 | 6.243 | 1.491/57.2 | asphere |
| 4 | 52.068 | 38.772 | air | asphere |
| 5 | 47.349 | 24.54 | 1.491/57.2 | asphere |
| 6 | -244.468 | 0.239 | air | asphere |
| 7 | 137.31 | 19.205 | 1.491/57.2 | asphere |
| 8 | -66.802 | 34.69 | air | asphere |
| 9 | -33.87 | 2 | 1.491/57.2 | asphere |
| 10 | infinity | 9.541926 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.981E-08 | 1.89E-11 | 1.219E-14 | 2.274E-18 | 2.37E-22 | 1.182E-25 |
| 2 | -5 | 2.238E-07 | 1.252E-11 | 2.159E-15 | 1.998E-18 | 5.325E-22 | -2.579E-25 |
| 3 | 0 | -6.941E-07 | -9.361E-11 | 4.423E-14 | 2.426E-17 | 6.12E-22 | -4.893E-24 |
| 4 | 0.01 | 3.545E-07 | 2.113E-10 | 3.29E-15 | -1.981E-16 | 1.905E-19 | 3.42E-22 |
| 5 | -1 | 6.922E-07 | -4.598E-11 | 9.031E-14 | -8.441E-17 | -3.861E-21 | -3.893E-24 |
| 6 | 0.01 | 6.657E-07 | 4.229E-10 | -4.867E-14 | -1.235E-16 | 1.87E-21 | 9.654E-24 |
| 7 | 0.01 | -8.942E-07 | -3.251E-10 | 8.248E-14 | 6.633E-17 | 1.286E-20 | -2.432E-24 |
| 8 | 0 | 1.801E-07 | 3.124E-10 | 1.344E-14 | 1.83E-18 | 1.112E-21 | -1.887E-24 |
| 9 | -1 | -9.686E-06 | 2.1E-09 | -1.94E-11 | 1.882E-14 | 1.225E-17 | -2.295E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.1 | mm | 0.6 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Conic constants: in the text of the patent the row K has fewer numbers than columns, so it does
  not say which surface each number belongs to. They were assigned with the tables I-A to VIII-A,
  which print the radius of the best fitting sphere of every aspheric surface. Values of 0.01 hardly
  change anything.
- Focal length: the table gives 59.65 with the printed index at the d line, 0.8 to 0.9 % more than
  the printed 59.1. The difference is the same in all eight lenses. Most of it goes away with the
  index of acrylic in green light (1.494), so the printed value is probably for the green picture
  tube. The tolerance is widened for this.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent a
  liquid and the face plate of the tube follow, which are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
