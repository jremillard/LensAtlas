# Camera lens, 15 elements, 14.332 mm, f/4.08

- lens: US8432621B2/example-1
- source: US8432621B2
- example: Example 1, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.332
- f_number: 4.08
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 15 elements and 7 aspheric surfaces. The focal length
is 14.332 mm at f/4.08, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.6204 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 41.7491 | 0.3 | air |  |
| 3 | 41.5162 | 6.6415 | 1.497 / 81.54 | element 2 |
| 4 | 357.858 | 0.15 | air |  |
| 5 | 48.9188 | 4.9283 | 1.618 / 63.33 | element 3 |
| 6 | 288.911 | 0.6 | air |  |
| 7 | -687.6047 | 1.2 | 1.8061 / 40.73 | element 4, asphere |
| 8 | 13.978 | 5.49 | air | asphere |
| 9 | -38.2514 | 0.9 | 1.8061 / 40.92 | element 5 |
| 10 | 50.487 | 0.15 | air |  |
| 11 | 25.2338 | 3.4509 | 1.80518 / 25.42 | element 6 |
| 12 | -34.3682 | 3.213 | air |  |
| 13 | -16.9874 | 0.9108 | 1.63387 / 23.38 | element 7, asphere |
| 14 | -11.6414 | 0.864 | 1.6968 / 55.53 | element 8 |
| 15 | -1425.5553 | 12.313 | air |  |
| 16 | infinity | 5.9791 | air | stop |
| 17 | 24.0151 | 2.5198 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -327.8187 | 0.15 | air | asphere |
| 19 | 29.8587 | 4.0523 | 1.618 / 63.33 | element 10 |
| 20 | -22.7427 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 422.9147 | 5.036 | air |  |
| 22 | 23.8537 | 9.0733 | 1.497 / 81.61 | element 12, asphere |
| 23 | -25.9203 | 5.38 | air | asphere |
| 24 | -34.4275 | 3.7999 | 1.53172 / 48.84 | element 13 |
| 25 | -15.9013 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | -144.2313 | 2.9352 | 1.69895 / 30.13 | element 15 |
| 27 | -81.4366 | 12.74 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 3235.153 | 1.84275E-05 | -1.54575E-07 | 5.69972E-10 | 0 |
| 8 | -0.635 | 3.66362E-05 | 3.64581E-08 | -1.24416E-09 | 0 |
| 13 | 0 | 3.93878E-06 | 0 | 0 | 0 |
| 17 | -0.916 | 4.59734E-06 | -3.83798E-07 | 8.50881E-09 | -1.29452E-10 |
| 18 | -9.237 | 1.13787E-05 | -3.88271E-07 | 8.80566E-09 | -1.34973E-10 |
| 22 | 3.131 | -3.46075E-06 | 2.00582E-07 | 1.72429E-09 | -1.34137E-11 |
| 23 | -0.832 | 9.49678E-05 | 4.91843E-07 | 1.8106E-09 | 5.03223E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.332 | mm | 0.0573 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.123 | mm | 0.0645 | printed | lens table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 40.0 deg | 11.15 | mm | 0.223 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 10.1222). The
  patent means something else, or the number was misread.
- The space after surface 6, 12, 15, 21, 27 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
