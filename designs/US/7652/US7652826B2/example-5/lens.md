# Zoom lens, 8 elements, 5.8 mm, f/2.91

- lens: US7652826B2/example-5
- source: US7652826B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 2.91
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens system and image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 5.8 mm at
f/2.91, with a half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -111.266 | 0.7 | 1.883 / 40.76 | element 1, asphere |
| 2 | 5.909 | 1.26 | air | asphere |
| 3 | 10.112 | 1.96 | 1.84666 / 23.78 | element 2 |
| 4 | 50.504 | 16.74 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.481 | 2.4 | 1.51633 / 64.14 | element 3, asphere |
| 7 | 11.342 | 0.5 | 1.90366 / 31.32 | element 4 |
| 8 | 4.207 | 2.15 | 1.62263 / 58.16 | element 5 |
| 9 | -252.084 | 0.14 | air | asphere |
| 10 | 9.356 | 1.25 | 1.497 / 81.54 | element 6 |
| 11 | 18.335 | 4.75 | air |  |
| 12 | -5.905 | 0.7 | 1.497 / 81.54 | element 7, asphere |
| 13 | 30.761 | 0.37 | air |  |
| 14 | 9.095 | 1 | 1.51823 / 58.9 | element 8 |
| 15 | 98.713 | 1 | air |  |
| 16 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.02756E-04 | 3.47805E-05 | -9.06023E-07 | 8.5302E-09 |
| 2 | 0 | -1.05771E-03 | 2.49321E-05 | -5.65594E-07 | -1.63882E-08 |
| 6 | -0.246 | -1.27449E-04 | -7.86582E-06 | 1.174E-06 | 0 |
| 9 | 5390.316 | 1.01581E-03 | 3.65454E-05 | 1.66136E-06 | 7.3286E-07 |
| 12 | 0.385 | -1.03478E-03 | -3.03171E-06 | -1.20709E-05 | 9.6585E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.74 | mm | 0.011 | printed | lens table of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 34.0 deg | 3.84 | mm | 0.0768 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 3.4293). The
  patent means something else, or the number was misread.
- The space after surface 4, 11, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
