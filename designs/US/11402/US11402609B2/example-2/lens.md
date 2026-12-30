# Wide-angle lens, 4 elements, 2.38 mm, f/1.42

- lens: US11402609B2/example-2
- source: US11402609B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.38
- f_number: 1.42
- half_field_deg: 73.07
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TAMRON CO., LTD. from the patent "Optical system and imaging apparatus". It has
4 elements and 4 aspheric surfaces. The focal length is 2.38 mm at f/1.42, with a half field of
73.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 73.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.213 | 0.8 | 1.9109 / 35.2 | element 1 |
| 2 | 5.656 | 3.153 | air |  |
| 3 | 10.382 | 0.8 | 1.6172 / 25 | element 2, asphere |
| 4 | 4.495 | 8.937 | air | asphere |
| 5 | infinity | 0.6 | air | stop |
| 6 | 10.312 | 1.916 | 1.9109 / 35.2 | element 3 |
| 7 | -119.476 | 2.463 | air |  |
| 8 | 7.476 | 2.385 | 1.535 / 55.63 | element 4, asphere |
| 9 | -14.003 | 2.5 | air | asphere |
| 10 | infinity | 0.3 | 1.5163 / 64.15 |  |
| 11 | infinity | 2 | air |  |
| 12 | infinity | 0.5 | 1.5163 / 64.15 |  |
| 13 | infinity | 0.895 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -6.13628 | 3.55948E-03 | -1.57445E-04 | 2.70385E-06 | -1.41667E-08 |
| 4 | -1.50056 | 5.72369E-03 | -8.99683E-05 | -5.54533E-06 | 2.76795E-07 |
| 8 | 0.297397 | -5.41806E-04 | 3.01951E-07 | 3.88254E-07 | -3.56819E-08 |
| 9 | -0.746456 | 1.30352E-03 | -4.45592E-06 | 4.03728E-07 | -2.19383E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.38 | mm | 0.00952 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
