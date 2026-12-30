# Zoom lens, 7 elements, 4.522 mm, f/2.52

- lens: US6785056B2/example-4
- source: US6785056B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.522
- f_number: 2.52
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic picture taking apparatus having a
zoom lens system". It has 7 elements and 3 aspheric surfaces. The focal length is 4.522 mm at
f/2.52.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90.526 | 0.7 | 1.6935 / 53.21 | element 1 |
| 2 | 6.9963 | 2.4 | air | asphere |
| 3 | 15.5562 | 1.6 | 1.84666 / 23.78 | element 2 |
| 4 | 35.457 | 14.08487 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 6.8717 | 1.7 | 1.8061 / 40.92 | element 3, asphere |
| 7 | -32.7562 | 0.2 | air |  |
| 8 | 10.9848 | 1.5 | 1.7725 / 49.6 | element 4 |
| 9 | -57.7545 | 0.6 | 1.84666 / 23.78 | element 5 |
| 10 | 4.8088 | 1.58469 | air |  |
| 11 | -23.4086 | 1.5 | 1.48749 / 70.23 | element 6 |
| 12 | -9.0966 | 1.61531 | air |  |
| 13 | 9.0801 | 1.5 | 1.58913 / 61.14 | element 7, asphere |
| 14 | 50 | 0.5 | air |  |
| 15 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2048 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.6705E-04 | 1.8556E-05 | -5.2741E-07 |
| 6 | 0 | -5.6147E-04 | 1.958E-05 | -2.9306E-06 |
| 13 | 0 | -9.7948E-04 | 4.3215E-05 | -2.2531E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52161 | mm | 0.0181 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 10, 12 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
