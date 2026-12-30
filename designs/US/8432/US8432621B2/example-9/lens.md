# Camera lens, 15 elements, 14.492 mm, f/4.08

- lens: US8432621B2/example-9
- source: US8432621B2
- example: Example 9, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.492
- f_number: 4.08
- half_field_deg: 38.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 15 elements and 7 aspheric surfaces. The focal length
is 14.492 mm at f/4.08, with a half field of 38.55 degrees.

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
- Half field: 38.546 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.9302 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 40.9035 | 0.3 | air |  |
| 3 | 40.4114 | 7.151 | 1.497 / 81.54 | element 2 |
| 4 | 495.9819 | 0.15 | air |  |
| 5 | 50.1867 | 4.8618 | 1.618 / 63.33 | element 3 |
| 6 | 262.522 | 0.6 | air |  |
| 7 | -698.1634 | 1.2 | 1.8061 / 40.73 | element 4, asphere |
| 8 | 12.264 | 5.49 | air | asphere |
| 9 | -45.3052 | 0.9 | 1.8061 / 40.92 | element 5 |
| 10 | 62.3258 | 0.15 | air |  |
| 11 | 22.5487 | 3.8729 | 1.80518 / 25.42 | element 6 |
| 12 | -32.3052 | 3.037 | air |  |
| 13 | -16.5286 | 0.5943 | 1.63387 / 23.38 | element 7, asphere |
| 14 | -13.3269 | 0.5808 | 1.6968 / 55.53 | element 8 |
| 15 | -932.4168 | 12.115 | air |  |
| 16 | infinity | 8.5943 | air | stop |
| 17 | 24.941 | 2.4958 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -365.2368 | 0.15 | air | asphere |
| 19 | 30.9852 | 3.4724 | 1.618 / 63.33 | element 10 |
| 20 | -21.9888 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 433.4589 | 2.5363 | air |  |
| 22 | 24.3808 | 8.3921 | 1.497 / 81.61 | element 12, asphere |
| 23 | -25.6069 | 5.38 | air | asphere |
| 24 | -31.637 | 3.9973 | 1.53172 / 48.84 | element 13 |
| 25 | -14.8445 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | -130.7616 | 2.8597 | 1.69895 / 30.13 | element 15 |
| 27 | -72.2106 | 13.897 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 3425.93 | 2.18362E-05 | -9.80298E-08 | 3.60665E-10 | 0 |
| 8 | -0.517 | 3.70362E-05 | 1.8391E-07 | 7.64526E-10 | 0 |
| 13 | 0 | 5.65472E-07 | 0 | 0 | 0 |
| 17 | -7.988 | 7.93184E-07 | -1.85356E-06 | 5.92816E-09 | -4.61679E-11 |
| 18 | 1411.903 | -7.04577E-05 | -2.03179E-06 | 2.0823E-08 | -1.45959E-10 |
| 22 | 0.124 | -1.31349E-05 | -2.77725E-07 | 2.08564E-08 | -8.59325E-11 |
| 23 | -0.769 | 7.81838E-05 | 3.16953E-07 | 2.67421E-09 | 1.20019E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.492 | mm | 0.058 | printed | lens table of Example 9 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.28 | mm | 0.0691 | printed | lens table of Example 9 in text.md |
| ih | image height of the chief ray, magnitude | 38.546 deg | 11.15 | mm | 0.223 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 10.1226). The
  patent means something else, or the number was misread.
- The space after surface 6, 12, 15, 27 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
