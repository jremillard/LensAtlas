# Projection lens, 9 elements, 10.6 mm

- lens: US6583940B2/embodiment-2
- source: US6583940B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Minolta Co., Ltd. from the patent "Projection system". It has 9 elements and
one aspheric surface. The focal length is 10.6 mm.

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
| 1 | 121.131 | 3.3 | 1.497 / 81.61 | element 1 |
| 2 | 22.354 | 6.6 | air |  |
| 3 | 31.402 | 4.4 | 1.493 / 58.34 | element 2 |
| 4 | 17.982 | 45.3 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | 26.817 | 2.3 | 1.618 / 63.39 | element 3 |
| 7 | 13.161 | 2 | air |  |
| 8 | 16.406 | 3.2 | 1.7552 / 27.53 | element 4 |
| 9 | 8954.958 | 2 | air |  |
| 10 | infinity | 5 | air | stop |
| 11 | infinity | 1.1 | air |  |
| 12 | -25.41 | 2.3 | 1.7552 / 27.53 | element 5 |
| 13 | 19.294 | 6.5 | 1.618 / 63.39 | element 6 |
| 14 | -20.547 | 0.67 | air |  |
| 15 | 186.679 | 1.7 | 1.6815 / 36.64 | element 7 |
| 16 | 24.261 | 3.5 | air |  |
| 17 | 120.686 | 4.8 | 1.4931 / 83.58 | element 8 |
| 18 | -29.273 | 0.3 | air |  |
| 19 | 29.605 | 6.8 | 1.4931 / 83.58 | element 9 |
| 20 | -42.262 | 3 | air |  |
| 21 | infinity | 24 | 1.5168 / 64.2 |  |
| 22 | infinity | 3.2 | air |  |
| 23 | infinity | 2.75 | 1.47069 / 67.39 |  |
| 24 | infinity | 2.104133 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.8 | -1.0852E-05 | -1.5264E-08 | -2.319E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 2.10413). The
  patent means something else, or the number was misread.
