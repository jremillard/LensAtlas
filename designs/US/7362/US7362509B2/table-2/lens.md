# Zoom lens, 6 elements, 4.98 mm

- lens: US7362509B2/table-2
- source: US7362509B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.98
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 6 elements and one
aspheric surface. The focal length is 4.98 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.782 | 1.3 | 1.8047 / 40.9 | element 1 |
| 2 | 3.542 | 1.6 | air |  |
| 3 | 5.939 | 1.4 | 1.84666 / 23.8 | element 2 |
| 4 | 10.737 | 9.95 | air |  |
| 5 | 6.027 | 1.3 | 1.48419 / 70 | element 3, asphere |
| 6 | -22.61 | 0.15 | air |  |
| 7 | 3.524 | 1.2 | 1.60342 / 38 | element 4 |
| 8 | 10.1 | 0.55 | 1.84666 / 23.8 | element 5 |
| 9 | 2.889 | 0.9 | air |  |
| 10 | 13.393 | 1.3 | 1.5145 / 63.1 | element 6 |
| 11 | -10.678 | 7.719472 | air | to the image |

Materials are index / Abbe number.

| surface | K | A10 | A12 |
|---|---|---|---|
| 5 | -1.0000286943 | -7.43342E-08 | -4.24872E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.98 | mm | 0.0199 | printed | lens table of Table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 7.71947). The
  patent means something else, or the number was misread.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
