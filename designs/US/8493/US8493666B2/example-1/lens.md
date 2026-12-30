# Zoom lens, 13 elements, 3.611 mm, f/2.44

- lens: US8493666B2/example-1
- source: US8493666B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.611
- f_number: 2.44
- half_field_deg: 42.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with
zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 3.611 mm at f/2.44, with
a half field of 42.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.09 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.336 | 1.2 | 1.8061 / 33.3 | element 1 |
| 2 | 56.017 | 6.4 | 1.59282 / 68.6 | element 2 |
| 3 | -363.559 | 0.18 | air |  |
| 4 | 47.435 | 3.1 | 1.59282 / 68.6 | element 3 |
| 5 | 108.741 | 0.5 | air |  |
| 6 | 135.649 | 0.7 | 1.883 / 40.8 | element 4, asphere |
| 7 | 8.307 | 6.08 | air | asphere |
| 8 | -32.885 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 27.488 | 0.2 | air |  |
| 10 | 18.026 | 1.9 | 1.92286 / 18.9 | element 6 |
| 11 | 121.04 | 28.1 | air |  |
| 12 | infinity | 14.64 | air |  |
| 13 | 9.867 | 3.9 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -61.033 | 1.04 | air | asphere |
| 15 | 45.528 | 0.6 | 1.64769 / 33.8 | element 8 |
| 16 | 10.04 | 0.34 | air |  |
| 17 | 13.322 | 0.7 | 1.804 / 46.6 | element 9 |
| 18 | 8.552 | 2.55 | 1.48749 / 70.2 | element 10 |
| 19 | -25.961 | 0.3 | air |  |
| 20 | infinity | 1.79 | air |  |
| 21 | 49.5 | 0.7 | 1.48749 / 70.2 | element 11 |
| 22 | 16.154 | 3.94 | air |  |
| 23 | 18.82 | 2.65 | 1.7859 / 44.2 | element 12 |
| 24 | -31.873 | 0.6 | 1.94595 / 18 | element 13 |
| 25 | -356.488 | 7.77 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 36.816 | 1.51224E-05 | -1.40667E-08 | -3.11437E-12 | 0 |
| 7 | 0.00280854 | -5.61496E-07 | -3.71099E-07 | 3.93714E-10 | 0 |
| 13 | -0.308184 | -6.13413E-05 | -1.82144E-07 | -8.15076E-09 | 2.62605E-10 |
| 14 | 0.199608 | 3.91461E-05 | -1.66528E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.611 | mm | 0.0144 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 12, 20, 22, 25, 27 of the patent is variable. The lens is given at
  one setting only, the first that the patent prints.
