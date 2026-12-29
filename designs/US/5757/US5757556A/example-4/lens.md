# Zoom lens, 6 elements, 38.07 to 74.99 mm, f/4.5 to 8.86

- lens: US5757556A/example-4
- source: US5757556A
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.07 to 74.99
- f_number: 4.5 to 8.86
- half_field_deg: 29.6 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 2 aspheric
surfaces. The focal length is 38.07 to 74.99 mm at f/4.5 to 8.86, with a half field of 29.6 to 16.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.065 behind surface 4, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 38.07 | 4.5 | 29.6 | 9.72 | 12.0123 |
| 2 | 54.45 | not given | not given | 5.46 | 26.991605 |
| 3 | 74.99 | 8.86 | 16.1 | 2.75 | 45.813132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.25 | 1.37 | 1.516016 / 56.8 | element 1 |
| 2 | 18.84 | 0.87 | air |  |
| 3 | -73.92 | 1 | 1.696797 / 55.5 | element 2 |
| 4 | 330.3 | 4.13 | air | asphere |
| 5 | 58.61 | 1 | 1.805181 / 25.4 | element 3 |
| 6 | 16.68 | 0.96 | air |  |
| 7 | 19.16 | 3.08 | 1.570989 / 50.8 | element 4 |
| 8 | -12.43 | d8 | air |  |
| 9 | -37.22 | 2.37 | 1.58306 / 30.2 | element 5, asphere |
| 10 | -23.96 | 4.89 | air |  |
| 11 | -10.27 | 1.31 | 1.729157 / 54.7 | element 6 |
| 12 | -49.74 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.256E-04 | 5.853E-07 | 1.364E-08 | 0 |
| 9 | 0 | 5.883E-05 | 4.94E-07 | -4.704E-09 | 4.225E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.07 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 54.45 | mm | 0.218 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 74.99 | mm | 0.3 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the stop between the front and the rear part of the first lens group, that is
  between surfaces 4 and 5
