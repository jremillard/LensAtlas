# Camera lens, 5 elements, 5.55 mm, f/2.87

- lens: US6239921B1/example-8
- source: US6239921B1
- example: Example 8, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 5.55 mm at f/2.87.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.041 | 1 | 1.5251 / 56.38 | element 1 |
| 2 | 3.248 | 2.191 | air | asphere |
| 3 | 11.415 | 1.798 | 1.85 / 40.04 | element 2 |
| 4 | -13.01 | 2.703 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 6.844 | 2.529 | 1.7725 / 49.77 | element 3 |
| 7 | -8.719 | 0.75 | 1.75 / 25.14 | element 4 |
| 8 | 5.135 | 1.715 | air |  |
| 9 | 6.722 | 2.597 | 1.5251 / 56.38 | element 5, asphere |
| 10 | -6.717 | 0.919 | air | asphere |
| 11 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 12 | infinity | 2.397875 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.8963E-03 | -9.8085E-05 | -2.6318E-05 |
| 9 | 0 | -2.2552E-04 | 7.2085E-05 | 6.8284E-07 |
| 10 | 0 | 2.1821E-03 | 1.0796E-05 | 7.2248E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
