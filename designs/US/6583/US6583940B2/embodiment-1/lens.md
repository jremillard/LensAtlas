# Projection lens, 9 elements, 10.604 mm

- lens: US6583940B2/embodiment-1
- source: US6583940B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.604
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Minolta Co., Ltd. from the patent "Projection system". It has 9 elements and
one aspheric surface. The focal length is 10.604 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.093 | 2.5 | 1.497 / 81.61 | element 1 |
| 2 | 18.897 | 5.2 | air |  |
| 3 | 24.049 | 3.5 | 1.493 / 58.34 | element 2 |
| 4 | 14.977 | 35 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | 22.125 | 1.7 | 1.618 / 63.39 | element 3 |
| 7 | 10.676 | 1.6 | air |  |
| 8 | 13.113 | 3 | 1.7552 / 27.53 | element 4 |
| 9 | 313.074 | 2.2 | air |  |
| 10 | infinity | 3 | air | stop |
| 11 | infinity | 1.3 | air |  |
| 12 | -26.785 | 1.3 | 1.7552 / 27.53 | element 5 |
| 13 | 15.268 | 5.2 | 1.618 / 63.39 | element 6 |
| 14 | -21.152 | 0.5 | air |  |
| 15 | -402.914 | 1 | 1.6815 / 36.64 | element 7 |
| 16 | 21.671 | 3 | air |  |
| 17 | 663.887 | 4 | 1.4931 / 83.58 | element 8 |
| 18 | -20.309 | 0.3 | air |  |
| 19 | 29.119 | 6.9 | 1.4931 / 83.58 | element 9 |
| 20 | -29.298 | 3 | air |  |
| 21 | infinity | 24 | 1.5168 / 64.2 |  |
| 22 | infinity | 3.2 | air |  |
| 23 | infinity | 2.75 | 1.47069 / 67.39 |  |
| 24 | infinity | 1.41421 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.8 | -1.6282E-05 | -2.8393E-08 | -8.6959E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.604 | mm | 0.0424 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.41421). The
  patent means something else, or the number was misread.
