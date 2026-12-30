# Camera lens, 15 elements, 14.188 mm, f/4.08

- lens: US8432621B2/example-8
- source: US8432621B2
- example: Example 8, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.188
- f_number: 4.08
- half_field_deg: 40.62
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 15 elements and 8 aspheric surfaces. The focal length
is 14.188 mm at f/4.08, with a half field of 40.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.6175 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.4565 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 41.1185 | 0.3 | air |  |
| 3 | 40.9224 | 6.1848 | 1.497 / 81.54 | element 2 |
| 4 | 320.4688 | 0.15 | air |  |
| 5 | 48.8237 | 4.9113 | 1.618 / 63.33 | element 3 |
| 6 | 291.729 | 0.6 | air |  |
| 7 | -646.5767 | 1.2 | 1.8061 / 40.73 | element 4, asphere |
| 8 | 13.676 | 5.49 | air | asphere |
| 9 | -36.7175 | 0.9 | 1.8061 / 40.92 | element 5 |
| 10 | 52.4486 | 0.15 | air |  |
| 11 | 24.247 | 3.5558 | 1.80518 / 25.42 | element 6 |
| 12 | -34.2058 | 3.029 | air |  |
| 13 | -17.7415 | 1.5854 | 1.68893 / 31.07 | element 7, asphere |
| 14 | -10.2856 | 0.8532 | 1.72916 / 54.68 | element 8, asphere |
| 15 | -1373.0337 | 11.864 | air |  |
| 16 | infinity | 6.7347 | air | stop |
| 17 | 24.6873 | 2.4399 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -368.8963 | 0.15 | air | asphere |
| 19 | 30.253 | 3.146 | 1.618 / 63.33 | element 10 |
| 20 | -23.0699 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 438.5839 | 4.855 | air |  |
| 22 | 23.4072 | 9.1342 | 1.497 / 81.61 | element 12, asphere |
| 23 | -25.6241 | 5.38 | air | asphere |
| 24 | -34.6912 | 4.2304 | 1.53172 / 48.84 | element 13 |
| 25 | -15.1642 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | -386.4639 | 3.1186 | 1.69895 / 30.13 | element 15 |
| 27 | -78.0172 | 12.817 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 2957.111 | 2.74897E-05 | -2.31031E-07 | 7.95684E-10 | 0 |
| 8 | -0.644 | 5.22147E-05 | 5.1031E-08 | -1.57179E-09 | 0 |
| 13 | 0 | 4.88971E-06 | -1.14353E-07 | 0 | 0 |
| 14 | 0 | -5.60472E-05 | 2.18529E-06 | 0 | 0 |
| 17 | -1.257 | 4.80756E-06 | -2.60055E-07 | 3.00456E-09 | -1.02819E-10 |
| 18 | -2195.35 | 5.38982E-06 | -2.15912E-07 | 3.2875E-09 | -1.09911E-10 |
| 22 | 1.755 | 1.54149E-05 | 3.03258E-07 | 1.72256E-09 | -2.02999E-12 |
| 23 | -0.358 | 1.01498E-04 | 6.06222E-07 | -2.38187E-11 | 7.96386E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.188 | mm | 0.0568 | printed | lens table of Example 8 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.2 | mm | 0.0648 | printed | lens table of Example 8 in text.md |
| ih | image height of the chief ray, magnitude | 40.6175 deg | 11.15 | mm | 0.223 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 10.1224). The
  patent means something else, or the number was misread.
- The space after surface 6, 12, 15, 21, 27 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
