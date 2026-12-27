# Camera lens, 7 elements, 1.25 mm

- lens: US7633688B2/example-5
- source: US7633688B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Image forming optical system". It has 7
elements and 2 aspheric surfaces. The focal length is 1.25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.3214 | 1 | 1.7859 / 44.2 | element 1 |
| 2 | 4.2461 | 2.405 | air |  |
| 3 | 6.4906 | 1 | 1.62041 / 60.29 | element 2 |
| 4 | 2.7866 | 2.2 | air |  |
| 5 | -14.0681 | 1 | 1.62041 / 60.29 | element 3 |
| 6 | 3.6367 | 1 | air |  |
| 7 | 10.2603 | 2.3 | 1.80518 / 25.42 | element 4 |
| 8 | -4.8061 | 1.78 | air |  |
| 9 | infinity | 0.615 | air |  |
| 10 | -31.8452 | 1 | 1.78472 / 25.68 | element 5 |
| 11 | 2.4643 | 3.5 | 1.60311 / 60.64 | element 6 |
| 12 | -4.0091 | 0.2 | air |  |
| 13 | 8.6154 | 2 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -8.8168 | 1.379 | air | asphere |
| 15 | infinity | 2.081 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.52 | air |  |
| 17 | infinity | 0.52 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 13 | 8.615 | -5.40588E-03 | 1.51109E-03 | -2.91534E-04 |
| 14 | -8.817 | -3.0806E-03 | 9.16385E-05 | 3.96691E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.25 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
