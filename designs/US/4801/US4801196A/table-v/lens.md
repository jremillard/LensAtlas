# Wide angle projection television lens, 59.3 mm F/1.16, table V

- lens: US4801196A/table-v
- source: US4801196A
- example: Table V, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.3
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
| 1 | 167.615 | 6.243 | 1.491/57.2 | asphere |
| 2 | 61.571 | 8.017 | air | asphere |
| 3 | 169.241 | 6 | 1.491/57.2 | asphere |
| 4 | 313.028 | 36.937 | air | asphere |
| 5 | 47.382 | 26 | 1.491/57.2 | asphere |
| 6 | -258.912 | 1.8 | air | asphere |
| 7 | 219.059 | 15.6 | 1.491/57.2 | asphere |
| 8 | -66.734 | 36.124 | air | asphere |
| 9 | -37.402 | 2 | 1.491/57.2 | asphere |
| 10 | infinity | 9.354213 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.387E-07 | 3.231E-10 | 1.228E-14 | 2.045E-17 | 3.842E-21 | -2.393E-25 |
| 2 | 0.01 | -4.902E-07 | -6.739E-10 | 6.822E-13 | -6.941E-17 | -9.358E-21 | 1.125E-22 |
| 3 | -0.1 | 2.103E-06 | 1.924E-10 | 3.72E-14 | 4.164E-18 | -7.504E-20 | -7.8E-23 |
| 4 | -0.1 | 3.272E-06 | 1.223E-09 | 2.758E-13 | -2.176E-16 | -5.323E-20 | -2.357E-22 |
| 5 | -1 | 5.561E-07 | 1.013E-11 | 1.21E-13 | -8.672E-17 | 2.01E-21 | 6.581E-24 |
| 6 | 0.01 | 1.745E-07 | 4.263E-10 | -8.047E-14 | -8.637E-17 | 1.253E-20 | 7.957E-24 |
| 7 | 0.01 | -1.424E-06 | -4.088E-10 | 3.77E-14 | 1.447E-17 | -3.821E-21 | -6.405E-24 |
| 8 | 0 | 1.481E-07 | 8.845E-11 | -3.592E-14 | 9.401E-19 | -1.344E-21 | -4.806E-24 |
| 9 | -1 | -1.133E-05 | 1.062E-08 | -2.544E-11 | 1.775E-14 | 8.784E-18 | -1.615E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.3 | mm | 0.6 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints -0.3770E-13 for the term F of surface 7. It is positive: only then the
  best fitting sphere of this surface has the radius -287.5 that Table V-A prints, and the rays meet
  within 0.2 instead of 1.5.
- Conic constants: in the text of the patent the row K has fewer numbers than columns, so it does
  not say which surface each number belongs to. They were assigned with the tables I-A to VIII-A,
  which print the radius of the best fitting sphere of every aspheric surface. Values of 0.01 hardly
  change anything.
- Focal length: the table gives 59.79 with the printed index at the d line, 0.8 to 0.9 % more than
  the printed 59.3. The difference is the same in all eight lenses. Most of it goes away with the
  index of acrylic in green light (1.494), so the printed value is probably for the green picture
  tube. The tolerance is widened for this.
- Last thickness: calculated for a screen at infinity and air behind the lens. In the patent a
  liquid and the face plate of the tube follow, which are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
