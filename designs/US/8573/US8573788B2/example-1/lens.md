# Projection lens, 14 elements, 12.7 mm, f/2

- lens: US8573788B2/example-1
- source: US8573788B2
- example: Example 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.7
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Image projecting apparatus having an optical element
shiftable in a direction having a component perpendicular to an optical axis". It has 14 elements
with 1 aspheric surface. The focal length is 12.7 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.676 | 5.95 | 1.7725 / 49.598 | asphere |
| 2 | 30.467 | 25.19 | air |  |
| 3 | 53.84 | 2.5 | 1.7725 / 49.598 |  |
| 4 | 25.982 | 12.23 | air |  |
| 5 | -28.973 | 2.9 | 1.497 / 81.546 |  |
| 6 | 123.759 | 11.53 | air |  |
| 7 | infinity | 8.5 | 1.72047 / 34.708 |  |
| 8 | -25.985 | 2.05 | 1.8081 / 22.761 |  |
| 9 | -55.782 | 3.79 | air |  |
| 10 | 205.639 | 6.95 | 1.72825 / 28.461 |  |
| 11 | -45.047 | 2.5 | 1.72825 / 55.53 |  |
| 12 | -132.769 | 42.34 | air |  |
| 13 | infinity | 19.31 | air | stop |
| 14 | 158.961 | 3.85 | 1.48749 / 70.236 |  |
| 15 | -79.516 | 1.91 | air |  |
| 16 | -321.443 | 2 | 1.83481 / 42.714 |  |
| 17 | 21.124 | 7.45 | 1.48749 / 70.236 |  |
| 18 | -46.82 | 2 | air |  |
| 19 | 153.948 | 7.25 | 1.48749 / 70.236 |  |
| 20 | -19.99 | 2 | 1.83481 / 42.714 |  |
| 21 | -200.567 | 2 | air |  |
| 22 | 222.965 | 9.15 | 1.497 / 81.546 |  |
| 23 | -26.49 | 2 | air |  |
| 24 | -152.455 | 3.65 | 1.8081 / 22.761 |  |
| 25 | -63.113 | 3.1 | air |  |
| 26 | infinity | 44.02 | 1.51633 / 64.142 | plane plate |
| 27 | infinity | 21 | 1.80518 / 25.432 | plane plate |
| 28 | infinity | 8.193079 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.52E-06 | -5.32E-10 | 4.87E-13 | -5.77E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.7 | mm | 0.318 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The same lens serves as numerical embodiment 2. The display distance is not printed, the paraxial
  image distance is used.
- The calculated focal length is 12.45, 2 % less than printed. The picture is sharp as printed and
  no single misprint explains the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
