# Camera lens, 5 elements, 24.29 mm, f/4.1

- lens: US12791839B2/example-7
- source: US12791839B2
- example: Example 7, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.29
- f_number: 4.1
- half_field_deg: 41.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and apparatus including
optical system". It has 5 elements and 2 aspheric surfaces. The focal length is 24.29 mm at f/4.1,
with a half field of 41.69 degrees.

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
- Half field: 41.69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.406 | 0.78 | 2.001 / 29.1 | element 1 |
| 2 | 12.421 | 1.66 | air |  |
| 3 | infinity | 1.24 | air | stop |
| 4 | -10.798 | 0.5 | 1.75211 / 25 | element 2 |
| 5 | 18.724 | 2.14 | 1.883 / 40.8 | element 3 |
| 6 | -21.507 | 0.61 | air |  |
| 7 | 45.977 | 2.35 | 1.90043 / 37.4 | element 4 |
| 8 | -21.959 | 5.02 | air |  |
| 9 | -9.73 | 1.7 | 1.535 / 55.7 | element 5, asphere |
| 10 | -18.575 | 15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | 1.46126E-04 | -9.47401E-07 |
| 10 | 0 | 2.69634E-04 | -8.89847E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.29 | mm | 0.0972 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15 | mm | 0.06 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
