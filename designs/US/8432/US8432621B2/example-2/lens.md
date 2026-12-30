# Camera lens, 15 elements, 14.366 mm, f/4.08

- lens: US8432621B2/example-2
- source: US8432621B2
- example: Example 2, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.366
- f_number: 4.08
- half_field_deg: 39.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 15 elements and 7 aspheric surfaces. The focal length
is 14.366 mm at f/4.08, with a half field of 39.25 degrees.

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
- Half field: 39.2545 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.3897 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 44.3575 | 0.3 | air |  |
| 3 | 44.0796 | 7.0885 | 1.497 / 81.54 | element 2 |
| 4 | 882.6874 | 0.15 | air |  |
| 5 | 47.7796 | 5.0286 | 1.618 / 63.33 | element 3 |
| 6 | 224.4121 | 0.6 | air |  |
| 7 | -685.7007 | 1.2 | 1.8061 / 40.73 | element 4, asphere |
| 8 | 14.3941 | 5.49 | air | asphere |
| 9 | -35.6461 | 0.9 | 1.8061 / 40.92 | element 5 |
| 10 | 56.7029 | 0.15 | air |  |
| 11 | 28.1342 | 3.3187 | 1.80518 / 25.42 | element 6 |
| 12 | -30.4471 | 2.825 | air |  |
| 13 | -16.5668 | 1.0178 | 1.63387 / 23.38 | element 7, asphere |
| 14 | -11.4759 | 0.9588 | 1.6968 / 55.53 | element 8 |
| 15 | -468.0874 | 12.781 | air |  |
| 16 | infinity | 5.7327 | air | stop |
| 17 | 21.0015 | 2.0097 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -132.0931 | 0.15 | air | asphere |
| 19 | 30.6052 | 4.5398 | 1.618 / 63.33 | element 10 |
| 20 | -26.7347 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 69.6493 | 4.727 | air |  |
| 22 | 22.6589 | 9.0605 | 1.497 / 81.61 | element 12, asphere |
| 23 | -29.0955 | 5.38 | air | asphere |
| 24 | -39.6822 | 3.6041 | 1.53172 / 48.84 | element 13 |
| 25 | -20.767 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | -93.003 | 2.8648 | 1.69895 / 30.13 | element 15 |
| 27 | -90.7097 | 12.902 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 3235.296 | 1.29998E-05 | -4.33275E-08 | 2.70798E-10 | 0 |
| 8 | -0.632 | 2.42753E-05 | 4.25746E-08 | 7.7302E-10 | 0 |
| 13 | 0 | 3.12761E-06 | 0 | 0 | 0 |
| 17 | -0.906 | -1.89094E-07 | -4.47423E-07 | 2.0506E-08 | -2.80321E-10 |
| 18 | -9.232 | -1.79345E-06 | -4.0242E-07 | 2.09141E-08 | -2.97477E-10 |
| 22 | 3.173 | -2.61272E-05 | 3.6949E-07 | -9.66544E-10 | -1.63856E-11 |
| 23 | -0.846 | 9.50088E-05 | 4.79662E-07 | 5.02353E-09 | 3.53529E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.366 | mm | 0.0575 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.285 | mm | 0.0651 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 39.2545 deg | 11.15 | mm | 0.223 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 10.122). The
  patent means something else, or the number was misread.
- The space after surface 6, 12, 15, 21, 27 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
