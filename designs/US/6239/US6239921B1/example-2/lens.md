# Camera lens, 5 elements, 4.45 mm, f/2.87

- lens: US6239921B1/example-2
- source: US6239921B1
- example: Example 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.45 mm at f/2.87.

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
| 1 | 7.686 | 3.626 | 1.84666 / 23.82 | element 1 |
| 2 | 6.424 | 0.981 | air |  |
| 3 | 11.553 | 1 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 2.905 | 6.624 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 24.958 | 0.75 | 1.7985 / 22.6 | element 3 |
| 7 | 5.195 | 3.108 | 1.7725 / 49.77 | element 4 |
| 8 | -8.873 | 1.211 | air |  |
| 9 | 6.159 | 2.516 | 1.5251 / 56.38 | element 5, asphere |
| 10 | -37.132 | 0.784 | air | asphere |
| 11 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 12 | infinity | 1.999491 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.3603E-03 | -1.7532E-04 | 2.861E-06 | 0 | 0 |
| 4 | 0 | 5.5611E-03 | 4.0608E-04 | -2.7235E-05 | 0 | 0 |
| 9 | 0 | 1.5732E-04 | 1.6687E-04 | -1.334E-05 | 8.9463E-07 | 0 |
| 10 | 0 | 2.2715E-03 | -2.6768E-05 | 5.9965E-05 | -9.1076E-06 | 5.5344E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
