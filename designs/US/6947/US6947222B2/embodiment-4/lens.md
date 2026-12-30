# Very wide projection lens with a prism inside, 6.8 mm, F/3, field 120 degrees

- lens: US6947222B2/embodiment-4
- source: US6947222B2
- example: Embodiment 4, table 4 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.82
- f_number: 3.0
- half_field_deg: 60.0
- wavelength_um: 0.5876
- reading: AI

## Description

An extremely wide lens for a projector that stands close to the screen, by Seiko Epson. A big prism
in the middle can fold the light. One surface is an aspheric layer of plastic on glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 531.34 | 11 | 1.60311/60.7 |  |
| 2 | 2838.87 | 0.1 | air |  |
| 3 | 149.577 | 4.5 | 1.77250/49.6 |  |
| 4 | 28.59 | 17.9 | air |  |
| 5 | 29.671 | 2.3 | 1.77250/49.6 |  |
| 6 | 22.91 | 0.5 | 1.54860/44.3 |  |
| 7 | 14.36 | 25 | air | asphere |
| 8 | infinity | 45 | 1.62004/36.3 |  |
| 9 | infinity | 5.574 | air |  |
| 10 | 70.03 | 1 | 1.80400/46.6 |  |
| 11 | 12.13 | 0.1 | air |  |
| 12 | 12.64 | 3.5 | 1.76182/26.6 |  |
| 13 | -235.77 | 1.627 | air |  |
| 14 | infinity | 10.736 | air | stop |
| 15 | 117.04 | 5 | 1.49700/81.6 |  |
| 16 | -16.625 | 0.1 | air |  |
| 17 | -21.01 | 4.35 | 1.72047/34.7 |  |
| 18 | 17.89 | 7.5 | 1.49700/81.6 |  |
| 19 | -52.23 | 0.1 | air |  |
| 20 | 154.69 | 7.85 | 1.49700/81.6 |  |
| 21 | -19.785 | 1.7 | 1.72047/34.7 |  |
| 22 | -36.25 | 0.1 | air |  |
| 23 | 389.78 | 8.5 | 1.48749/70.1 |  |
| 24 | -21.14 | 6.6 | air | asphere |
| 25 | infinity | 37 | 1.51633/64.1 |  |
| 26 | infinity | -0.09220977 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.118836 | -4.6878E-06 | 6.57E-10 | -1.7687E-11 | 2.1981E-14 |
| 24 | -1.6613 | -9.2184E-07 | -1.5153E-08 | 3.6094E-12 | -6.4012E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.82 | mm | 0.0273 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10: the index is 1.74320 / 49.3 in this table. 1.80400 / 46.6 is taken, as in tables 1 and
  2, which have the same lens. Only with it follow the printed focal lengths of the whole lens
  (6.82) and of the second group (31.2), and the greatest height of the picture (11.5 at 60
  degrees).
- The table was read by an AI from the text of the patent and traced before it was taken.
