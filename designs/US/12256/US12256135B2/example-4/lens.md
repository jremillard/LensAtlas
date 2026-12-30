# Camera lens, 7 elements, 12.94 mm, f/2.8

- lens: US12256135B2/example-4
- source: US12256135B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.94
- f_number: 2.8
- half_field_deg: 31.36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 7 elements and 4 aspheric surfaces. The focal length is 12.94 mm at f/2.8,
with a half field of 31.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.508 | 1.1 | 1.6968 / 55.5 | element 1 |
| 2 | 10.717 | 1 | air |  |
| 3 | infinity | 1.02 | air | stop |
| 4 | -13.463 | 0.4 | 1.69895 / 30.1 | element 2 |
| 5 | 4.776 | 1.39 | 1.83481 / 42.7 | element 3 |
| 6 | -9.237 | 0.16 | air |  |
| 7 | -16.299 | 0.43 | 1.5311 / 55.9 | element 4, asphere |
| 8 | -187.887 | 1.34 | air | asphere |
| 9 | -2.854 | 0.86 | 1.92286 / 20.9 | element 5 |
| 10 | -4.834 | 0.42 | air |  |
| 11 | -4.029 | 0.55 | 1.5311 / 55.9 | element 6, asphere |
| 12 | -5.433 | 0.15 | air | asphere |
| 13 | 132.002 | 2.5 | 2.001 / 29.1 | element 7 |
| 14 | -13.257 | 4.1799 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -8.03294E-03 | 6.42603E-04 | -1.71864E-05 | -2.1821E-05 | 5.95829E-06 | -3.26994E-07 |
| 8 | 0 | -9.37478E-03 | 5.54245E-04 | -6.6946E-05 | -6.99311E-06 | 1.91513E-06 | -4.3153E-08 |
| 11 | 0 | 2.04929E-03 | 2.43258E-04 | -7.52984E-05 | 7.10962E-06 | -4.53349E-07 | 1.70146E-08 |
| 12 | 0 | 2.56257E-03 | 2.07946E-04 | -4.35551E-05 | 3.28693E-06 | -1.10371E-07 | 1.45867E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.94 | mm | 0.0518 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.19 | mm | 0.0168 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
