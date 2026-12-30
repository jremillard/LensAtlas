# Camera lens, 7 elements, 3.7 mm, f/2.8

- lens: US6900947B2/example-2
- source: US6900947B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 7 elements and 2
aspheric surfaces. The focal length is 3.7 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.622 | 0.8 | 1.8042 / 46.5 | element 1 |
| 2 | 3.415 | 1.446 | air | asphere |
| 3 | 5.592 | 1.65193 | 1.84666 / 23.78 | element 2 |
| 4 | 9.598 | 11.539 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 6.033 | 1.344 | 1.80518 / 25.46 | element 3, asphere |
| 7 | 3.937 | 1.768 | 1.8042 / 46.5 | element 4 |
| 8 | -4.807 | 0.8 | 1.5927 / 35.45 | element 5 |
| 9 | 4.664 | 0.986 | air |  |
| 10 | 11.144 | 1.017 | 1.58913 / 61.25 | element 6 |
| 11 | -33.891 | 3.643 | air |  |
| 12 | 8.711 | 1.248 | 1.618 / 63.39 | element 7 |
| 13 | 89.713 | 0.7577 | air |  |
| 14 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.218189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.83638 | 1.0888E-03 | 2.2967E-05 | 7.7583E-07 | -1.4352E-08 |
| 6 | 0.1149 | -9.3987E-04 | 2.3171E-05 | -1.9816E-05 | 2.3207E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
