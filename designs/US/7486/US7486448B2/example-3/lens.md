# Zoom lens, 7 elements, 4.71 to 16.98 mm, f/2.88 to 5.91

- lens: US7486448B2/example-3
- source: US7486448B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.71 to 16.98
- f_number: 2.88 to 5.91
- half_field_deg: 37.15 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 3 aspheric surfaces. The focal length is 4.71 to 16.98 mm at f/2.88 to 5.91, with a
half field of 37.15 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.71 | 2.88 | 37.15 | 12.3 | 3.22 | 4.02 | 0.539561 |
| 2 | 10.66 | not given | not given | 3.32 | 10.86 | 3.67 | 0.544911 |
| 3 | 16.98 | 5.91 | 11.9 | 0.79 | 19.14 | 2.7 | 0.548152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.865 | 1.35 | 1.86 / 40 | element 1, asphere |
| 2 | 4.505 | 2.33 | air | asphere |
| 3 | 8.488 | 1.55 | 1.92286 / 18.9 | element 2 |
| 4 | 15.48 | d4 | air |  |
| 5 | infinity | -0.49 | air | stop |
| 6 | 4.122 | 1.9 | 1.76614 / 49.1 | element 3, asphere |
| 7 | 6.381 | 0.6 | 1.761821 / 26.5 | element 4 |
| 8 | 3.682 | 0.51 | air |  |
| 9 | 8.783 | 0.5 | 1.721507 / 29.2 | element 5 |
| 10 | 3.401 | 2.2 | 1.638539 / 55.4 | element 6 |
| 11 | -13.515 | d11 | air |  |
| 12 | 14.873 | 1.35 | 1.622992 / 58.2 | element 7 |
| 13 | 89.039 | d13 | air |  |
| 14 | infinity | 0.22 | 1.54427 / 70.6 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.73348 | 7.56592E-05 | 2.32097E-06 | -7.13685E-08 | 6.30471E-10 |
| 2 | -1.82298 | 1.71228E-03 | -4.94715E-06 | 3.74119E-07 | -5.32713E-09 |
| 6 | -0.313943 | -1.6025E-04 | 1.59248E-06 | 0 | -3.5E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.71 | mm | 0.0188 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 10.66 | mm | 0.0426 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.98 | mm | 0.0679 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
