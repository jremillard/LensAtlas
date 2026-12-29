# Camera lens, 5 elements, 6 mm, f/2.87

- lens: US6239921B1/example-1
- source: US6239921B1
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 6 mm at f/2.87.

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
| 1 | 6.667 | 2.095 | 1.84666 / 23.82 | element 1 |
| 2 | 7.636 | 0.1 | air |  |
| 3 | 5.781 | 1 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 2.44 | 3.696 | air | asphere |
| 5 | infinity | 1.089 | air | stop |
| 6 | -12.819 | 0.75 | 1.7985 / 22.6 | element 3 |
| 7 | 7.663 | 3.435 | 1.7725 / 49.77 | element 4 |
| 8 | -5.75 | 0.763 | air |  |
| 9 | 5.439 | 3.498 | 1.5251 / 56.38 | element 5, asphere |
| 10 | 30.968 | 1.164 | air | asphere |
| 11 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 12 | infinity | 2.008891 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.9534E-03 | -1.4479E-04 | 5.1131E-06 | 0 | 0 |
| 4 | 0 | 4.4462E-03 | 2.3604E-06 | -1.6909E-06 | 0 | 0 |
| 9 | 0 | 5.9406E-04 | 4.3131E-05 | -3.6203E-06 | 2.4261E-07 | 0 |
| 10 | 0 | 3.2149E-03 | -9.2707E-05 | 5.675E-05 | 0 | 4.4164E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
