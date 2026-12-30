# Camera lens, 15 elements, 14.211 mm, f/4.08

- lens: US8432621B2/example-6
- source: US8432621B2
- example: Example 6, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.211
- f_number: 4.08
- half_field_deg: 39.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 15 elements and 9 aspheric surfaces. The focal length
is 14.211 mm at f/4.08, with a half field of 39.21 degrees.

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
- Half field: 39.2145 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.8298 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 41.6724 | 0.3 | air |  |
| 3 | 41.4242 | 6.0222 | 1.497 / 81.54 | element 2 |
| 4 | 357.8105 | 0.15 | air |  |
| 5 | 49.0698 | 5.8669 | 1.618 / 63.33 | element 3 |
| 6 | 255.1984 | 0.6 | air |  |
| 7 | -687.9791 | 1.2 | 1.8061 / 40.73 | element 4, asphere |
| 8 | 13.0915 | 5.49 | air | asphere |
| 9 | -41.8724 | 0.9 | 1.8061 / 40.92 | element 5 |
| 10 | 52.3232 | 0.15 | air |  |
| 11 | 24.7148 | 3.424 | 1.80518 / 25.42 | element 6 |
| 12 | -34.7274 | 3.191 | air |  |
| 13 | -16.8851 | 0.8612 | 1.63387 / 23.38 | element 7, asphere |
| 14 | -11.6934 | 0.7499 | 1.6968 / 55.53 | element 8 |
| 15 | -1031.1238 | 12.275 | air |  |
| 16 | infinity | 6.1927 | air | stop |
| 17 | 23.6085 | 2.533 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -368.9345 | 0.15 | air | asphere |
| 19 | 29.77 | 3.6178 | 1.618 / 63.33 | element 10 |
| 20 | -21.8683 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 416.6196 | 4.954 | air |  |
| 22 | 23.6824 | 9.0649 | 1.497 / 81.61 | element 12, asphere |
| 23 | -26.1603 | 5.38 | air | asphere |
| 24 | -34.7411 | 3.9622 | 1.53172 / 48.84 | element 13, asphere |
| 25 | -15.7371 | 1.2 | 1.883 / 40.76 | element 14, asphere |
| 26 | -151.7533 | 3.1463 | 1.69895 / 30.13 | element 15 |
| 27 | -75.5582 | 12.602 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 3194.054 | 2.009E-05 | -1.35328E-07 | 4.88771E-10 | 0 |
| 8 | -0.74 | 4.53722E-05 | 4.58905E-08 | -4.75492E-10 | 0 |
| 13 | 0 | 4.59445E-06 | 0 | 0 | 0 |
| 17 | -1.71 | 3.08157E-06 | -1.09994E-06 | 2.00617E-08 | -3.16199E-10 |
| 18 | 32.506 | -1.49099E-06 | -1.08239E-06 | 1.71551E-08 | -2.81766E-10 |
| 22 | 2.753 | -3.63208E-07 | 1.08356E-07 | 8.32948E-12 | 2.88447E-12 |
| 23 | -0.727 | 1.04239E-04 | 2.3158E-07 | 2.45927E-09 | 1.86709E-11 |
| 24 | 0 | 1.5487E-06 | -2.59516E-07 | 0 | 0 |
| 25 | 0 | 2.4761E-07 | 2.8536E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.211 | mm | 0.0568 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 15.985 | mm | 0.0639 | printed | lens table of Example 6 in text.md |
| ih | image height of the chief ray, magnitude | 39.2145 deg | 11.15 | mm | 0.223 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 10.1227). The
  patent means something else, or the number was misread.
- The space after surface 6, 12, 15, 21, 27 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
