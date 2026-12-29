# Zoom lens, 7 elements, 40 to 60 mm, f/4.5 to 5.6

- lens: US4659186A/example-3
- source: US4659186A
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 4.5 to 5.6
- half_field_deg: 28.4 to 19.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small size zoom lens". It has 7 elements and
one aspheric surface. The focal length is 40 to 60 mm at f/4.5 to 5.6, with a half field of 28.4 to
19.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 40 | 4.5 | 28.4 | 27.19 | 4.979387 |
| 2 | 50 | not given | not given | 21.02 | 17.021066 |
| 3 | 60 | 5.6 | 19.85 | 16.91 | 29.048488 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.82 | 1.79 | 1.7725 / 49.6 | element 1 |
| 2 | -403.16 | 0.84 | air |  |
| 3 | -18.59 | 4.29 | 1.79952 / 42.2 | element 2 |
| 4 | 42.51 | 1.04 | air |  |
| 5 | -332.93 | 1.55 | 1.7725 / 49.6 | element 3 |
| 6 | -28.21 | 0.15 | air |  |
| 7 | 109.47 | 1 | 1.6727 / 32.1 | element 4 |
| 8 | 33.28 | 4.44 | 1.60311 / 60.7 | element 5 |
| 9 | -18.91 | d9 | air |  |
| 10 | -26.71 | 1 | 1.755 / 52.3 | element 6, asphere |
| 11 | 96.39 | 0.59 | air |  |
| 12 | 219.29 | 4.19 | 1.66892 / 45 | element 7 |
| 13 | -105.1 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|
| 10 | 0 | -1.775E-06 | 3.859E-09 | 6.606E-13 | -4.289E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
