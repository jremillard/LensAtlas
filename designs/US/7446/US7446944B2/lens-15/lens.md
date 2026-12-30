# Camera lens, 12 elements, 49.99 mm

- lens: US7446944B2/lens-15
- source: US7446944B2
- example: Lens 15, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.99
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Carl Zeiss AG from the patent "Objective lens". It has 12 elements and one aspheric
surface. The focal length is 49.99 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -290.07 | 4 | 1.48751 / 70.4 | element 1 |
| 3 | 50.119 | 16.2 | air |  |
| 4 | -122.32 | 7.5 | 1.75528 / 27.58 | element 2 |
| 5 | -70.795 | 11.7 | air |  |
| 6 | -52.708 | 4.1 | 1.65416 / 39.63 | element 3 |
| 7 | -658.79 | 1.3 | air |  |
| 8 | 434.01 | 18 | 1.52875 / 76.97 | element 4 |
| 9 | -60.43 | 0.3 | air |  |
| 10 | 78.863 | 15.4 | 1.49702 / 81.54 | element 5 |
| 11 | -196.68 | 10.361 | air |  |
| 12 | 46.639 | 16.7 | 1.72005 / 43.69 | element 6 |
| 13 | -143.3 | 4 | 1.65416 / 39.63 | element 7 |
| 14 | 103.66 | 1 | air |  |
| 15 | 92.48961 | 4 | 1.71743 / 29.62 | element 8, asphere |
| 16 | 31.623 | 9.32 | air |  |
| 17 | infinity | 7 | air | stop |
| 18 | -31.851 | 4 | 1.67276 / 32.21 | element 9 |
| 19 | 114.65 | 3.56 | air |  |
| 20 | -170.31 | 7.3 | 1.74104 / 52.64 | element 10 |
| 21 | -47.315 | 0.2 | air |  |
| 22 | 202.42 | 7.5 | 1.52857 / 76.97 | element 11 |
| 23 | -74.452 | 0.2 | air |  |
| 24 | 69.783 | 10.4 | 1.49702 / 81.54 | element 12 |
| 25 | -82.937 | 36.004 | air |  |
| 26 | infinity | -0.021573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -1.132E-06 | 4.95E-10 | -1.325E-13 | 6.213E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.99 | mm | 0.2 | printed | lens table of Lens 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
