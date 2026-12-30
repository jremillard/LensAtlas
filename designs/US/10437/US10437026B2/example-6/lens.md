# Zoom lens, 13 elements, 18.5 mm, f/3.6

- lens: US10437026B2/example-6
- source: US10437026B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for zooming the zoom lens system". It has 13 elements and one aspheric surface. The focal length is
18.5 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.712 | 1.9 | 1.54 / 59.45 | element 1 |
| 2 | 15.971 | 0.2 | 1.5539 / 38.09 | element 2 |
| 3 | 13.618 | 9.7 | air | asphere |
| 4 | 87.982 | 1.3 | 1.5168 / 64.1 | element 3 |
| 5 | 25.7 | 1.2 | air |  |
| 6 | 22.185 | 3.2 | 1.7283 / 28.46 | element 4 |
| 7 | 38.952 | 33.24 | air |  |
| 8 | 23.434 | 1 | 1.7552 / 27.51 | element 5 |
| 9 | 13.559 | 4.1 | 1.5168 / 64.1 | element 6 |
| 10 | -130.808 | 0.1 | air |  |
| 11 | 36.669 | 2.2 | 1.5182 / 58.94 | element 7 |
| 12 | -206.683 | 0.9 | air |  |
| 13 | infinity | 4.2 | air | stop |
| 14 | -32.479 | 2.4 | 1.795 / 28.69 | element 8 |
| 15 | -11.321 | 1.3 | 1.72 / 50.23 | element 9 |
| 16 | 368.302 | 1 | air |  |
| 17 | 150 | 1.5 | 1.7432 / 49.31 | element 10 |
| 18 | 47.176 | 11.53 | air |  |
| 19 | -314.793 | 3.2 | 1.5168 / 64.1 | element 11 |
| 20 | -24.314 | 0.2 | air |  |
| 21 | 57.333 | 4.8 | 1.5168 / 64.1 | element 12 |
| 22 | -18.137 | 1 | 1.7552 / 27.51 | element 13 |
| 23 | -60.079 | 39.065772 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.0631E-05 | 4.2621E-08 | -6.239E-11 | 3.771E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.71 | mm | 0.159 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3: the patent prints κ = 0 in a formula with the root of 1 - κ h²/r², where a sphere has κ
  = 1. That is a parabola, K = -1. This file had K = 0 before. With K = -1 the blur on the axis is
  about 3 times smaller, and over the field about 24 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 39.0658). The
  patent means something else, or the number was misread.
- The space after surface 7, 12, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
- Conic of surface 3: the table prints 1 for the conical coefficient, which would be a sphere (K =
  0) in the equation of the patent. With it the lens is far from sharp at the long focal lengths.
  With K = -1 all positions are sharp. Example 11, whose surface 3 is alike, prints 0, which is K =
  -1.
