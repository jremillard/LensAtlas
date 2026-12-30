# Zoom lens, 8 elements, 4.509 mm, f/2.52

- lens: US6785056B2/example-2
- source: US6785056B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.509
- f_number: 2.52
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic picture taking apparatus having a
zoom lens system". It has 8 elements and 3 aspheric surfaces. The focal length is 4.509 mm at
f/2.52.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0547 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 5.3746 | 2.1 | air |  |
| 3 | -110.7152 | 1.1 | 1.6935 / 53.21 | element 2, asphere |
| 4 | 26.5615 | 0.2 | air |  |
| 5 | 7.9348 | 1.6 | 1.84666 / 23.78 | element 3 |
| 6 | 10.5244 | 13.23777 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 5.9452 | 1.7 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -27.4015 | 0.2 | air |  |
| 10 | 12.7674 | 1.5 | 1.7725 / 49.6 | element 5 |
| 11 | 184.0467 | 0.6 | 1.84666 / 23.78 | element 6 |
| 12 | 4.0178 | 1.51294 | air |  |
| 13 | -70.2155 | 1.5 | 1.48749 / 70.23 | element 7 |
| 14 | -9.1337 | 1.50837 | air |  |
| 15 | 7.5302 | 1.5 | 1.48749 / 70.23 | element 8, asphere |
| 16 | 50 | 0.5 | air |  |
| 17 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.2094 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.163E-04 | -1.1384E-05 | 4.5936E-07 |
| 8 | 0 | -8.382E-04 | 1.6127E-05 | -3.4324E-06 |
| 15 | 0 | -9.4093E-05 | 2.491E-05 | -3.0519E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.50859 | mm | 0.018 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
