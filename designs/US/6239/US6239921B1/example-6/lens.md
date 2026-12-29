# Camera lens, 5 elements, 4.75 mm, f/2.87

- lens: US6239921B1/example-6
- source: US6239921B1
- example: Example 6, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 4.75 mm at f/2.87.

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
| 1 | -60.794 | 1.559 | 1.5251 / 56.38 | element 1, asphere |
| 2 | 3.544 | 4.348 | air | asphere |
| 3 | 8.536 | 2.048 | 1.85 / 40.04 | element 2 |
| 4 | -19.714 | 2.87 | air |  |
| 5 | infinity | 1.172 | air | stop |
| 6 | -7.595 | 0.75 | 1.7985 / 22.6 | element 3 |
| 7 | 7.749 | 3.104 | 1.7725 / 49.77 | element 4 |
| 8 | -7.279 | 0.725 | air |  |
| 9 | 5.33 | 2.033 | 1.5251 / 56.38 | element 5, asphere |
| 10 | 25.028 | 0.99 | air |  |
| 11 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 12 | infinity | 2.001412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.735E-03 | -7.3617E-05 | 1.3305E-06 |
| 2 | 0 | 8.6937E-04 | 4.3329E-05 | -2.3618E-05 |
| 9 | 0 | -1.1375E-03 | 1.2458E-06 | -1.2147E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
