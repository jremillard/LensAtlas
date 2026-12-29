# Zoom lens, 8 elements, 7.12 to 20.74 mm, f/2.46 to 3.09

- lens: US6456441B2/example-2
- source: US6456441B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.12 to 20.74
- f_number: 2.46 to 3.09
- half_field_deg: 32.6 to 12.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 7.12 to 20.74 mm at f/2.46
to 3.09, with a half field of 32.6 to 12.35 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.12 | 2.46 | 32.6 | 0.6 | 24.38 | 6.2 | 1.98 | 2.00496 |
| 2 | 9.73 | not given | not given | 4.42 | 16.07 | 7.47 | 2.51 | 2.013263 |
| 3 | 12.15 | not given | not given | 7.37 | 10.95 | 8.26 | 3.11 | 2.0099 |
| 4 | 16.71 | not given | not given | 12.18 | 4.96 | 9.53 | 4.09 | 1.994026 |
| 5 | 20.74 | 3.09 | 12.35 | 16.13 | 2.16 | 11 | 4.43 | 1.98898 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.033 | 3.72 | 1.51633 / 64.1 | element 1 |
| 2 | -305.34 | d2 | air |  |
| 3 | 43.246 | 1.1 | 1.834 / 37.2 | element 2 |
| 4 | 12.333 | 3.79 | air |  |
| 5 | -131.086 | 0.9 | 1.744 / 44.8 | element 3 |
| 6 | 13.024 | 1.61 | air |  |
| 7 | 15.775 | 2.96 | 1.84666 / 23.9 | element 4 |
| 8 | 93.231 | d8 | air |  |
| 9 | infinity | 1.2 | air | stop |
| 10 | 9.337 | 1.9 | 1.883 / 40.8 | element 5 |
| 11 | 317.699 | 0.2 | air |  |
| 12 | 11.319 | 2.67 | 1.7433 / 49.3 | element 6, asphere |
| 13 | -21.18 | 0.9 | 1.84666 / 23.9 | element 7 |
| 14 | 5.605 | d14 | air |  |
| 15 | 14.085 | 2.06 | 1.8061 / 40.7 | element 8, asphere |
| 16 | -425.794 | d16 | air |  |
| 17 | infinity | 3.39 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.3973 | -1.935E-04 | -5.3568E-06 | 9.4519E-08 | -1.3834E-09 |
| 15 | 0.68658 | -7.9908E-05 | 2.092E-08 | -1.1588E-10 | -7.062E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.12 | mm | 0.0285 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.73 | mm | 0.0389 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.15 | mm | 0.0486 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 16.71 | mm | 0.0668 | printed | lens table of Example 2 in text.md |
| f_5 | focal length | position 5 | 20.74 | mm | 0.083 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
