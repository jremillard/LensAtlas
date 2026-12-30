# Zoom lens, 7 elements, 5.9 mm, f/3.6

- lens: US7388716B2/example-3
- source: US7388716B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.9
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable magnification optical system and
imaging device". It has 7 elements and 3 aspheric surfaces. The focal length is 5.9 mm at f/3.6.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.104 | 0.8 | 1.84481 / 40.48 | element 1 |
| 2 | 4.88 | 1.575 | air | asphere |
| 3 | 7.343 | 1.332 | 1.7985 / 22.6 | element 2 |
| 4 | 14.627 | 14.119 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.858 | 2.356 | 1.85 / 40.04 | element 3, asphere |
| 7 | -19.976 | 0.71 | 1.74141 / 24.62 | element 4 |
| 8 | 3.768 | 0.831 | air |  |
| 9 | 12.575 | 0.906 | 1.7937 / 38.06 | element 5 |
| 10 | -36.776 | 5.375 | air |  |
| 11 | -8.456 | 0.7 | 1.84805 / 28.68 | element 6 |
| 12 | -21.855 | 0.1 | air |  |
| 13 | 17.655 | 2.337 | 1.63546 / 56.77 | element 7, asphere |
| 14 | -8.748 | 2.556 | air |  |
| 15 | infinity | 0.5 | 1.54426 / 69.6 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.2254131E-04 | -5.6309851E-05 | 3.2891448E-06 | -1.5892769E-07 |
| 6 | 0 | -4.1674035E-04 | -1.5929099E-05 | -6.3566809E-07 | -2.3607655E-08 |
| 13 | 0 | -4.4981911E-04 | 5.8942905E-06 | -1.3834196E-07 | 1.9768636E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 10, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
