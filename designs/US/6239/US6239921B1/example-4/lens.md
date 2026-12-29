# Camera lens, 5 elements, 5.55 mm, f/2.87

- lens: US6239921B1/example-4
- source: US6239921B1
- example: Example 4, in text.md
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

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 2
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
| 1 | -70.857 | 1 | 1.5251 / 56.38 | element 1 |
| 2 | 3.302 | 2.51 | air | asphere |
| 3 | 7.737 | 1.925 | 1.85 / 40.04 | element 2 |
| 4 | -15.335 | 2.393 | air |  |
| 5 | infinity | 1.243 | air | stop |
| 6 | -5.496 | 0.75 | 1.7985 / 22.6 | element 3 |
| 7 | 11.968 | 3.132 | 1.7725 / 49.77 | element 4 |
| 8 | -6.447 | 0.1 | air |  |
| 9 | 9.647 | 1.976 | 1.5251 / 56.38 | element 5, asphere |
| 10 | -16.176 | 1.339 | air |  |
| 11 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 12 | infinity | 3.231676 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.116E-03 | -6.8934E-05 | -2.1582E-05 |
| 9 | 0 | -8.9304E-04 | 1.1368E-05 | -7.8938E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
