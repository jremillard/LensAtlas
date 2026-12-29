# Projection lens, 6 elements, 163.219 mm, f/6.8

- lens: US5699195A/table-1
- source: US5699195A
- example: Table 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 163.219
- f_number: 6.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Proxima Corporation from the patent "Projection lens arrangement and method of
using same". It has 6 elements and one aspheric surface. The focal length is 163.219 mm at f/6.8,
with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.781993 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38 | 6.902461 | 1.744 / 44.72 | element 1 |
| 2 | 228.6 | 2.43829 | air |  |
| 3 | 417.45 | 2 | 1.744 / 44.72 | element 2 |
| 4 | 35.49 | 5.563986 | air |  |
| 5 | infinity | 0.16769 | air | stop |
| 6 | 91.6 | 3.181673 | 1.7552 / 22.58 | element 3 |
| 7 | 378.06 | 1.322511 | air |  |
| 8 | -99.8 | 2.920215 | 1.7552 / 22.58 | element 4 |
| 9 | 72.58 | 15.165019 | 1.65844 / 50.88 | element 5 |
| 10 | -73.33 | 138 | air |  |
| 11 | infinity | 2 | 1.491 / 61.38 | element 6 |
| 12 | -76.33914 | 9.908063 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 12 | -0.796023 | 1.6981E-12 | -1.97023E-17 | 2.27359E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 163.219 | mm | 0.653 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
