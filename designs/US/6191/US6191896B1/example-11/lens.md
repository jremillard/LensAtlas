# Zoom lens, 5 elements, 6.05 to 17.93 mm, f/2.85 to 4.9

- lens: US6191896B1/example-11
- source: US6191896B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 17.93
- f_number: 2.85 to 4.9
- half_field_deg: 27.9 to 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 5 elements and one aspheric surface. The focal length is 6.05 to 17.93 mm at f/2.85 to
4.9, with a half field of 27.9 to 10.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 6.05 | 2.85 | 27.9 | 15.33 | 4.42 | 7.9 | 0.495421 |
| 2 | 11.5 | not given | not given | 4.75 | 3.61 | 13.84 | 0.499336 |
| 3 | 17.93 | 4.9 | 10.1 | 0.8 | 3.25 | 20.6 | 0.494061 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.51 | 1.5 | 1.72874 / 49.2 | element 1, asphere |
| 2 | 5.501 | 1.33 | air |  |
| 3 | 7.503 | 1.9 | 1.847 / 23.8 | element 2 |
| 4 | 13 | d4 | air |  |
| 5 | 6.857 | 2.3 | 1.656555 / 56.4 | element 3 |
| 6 | -19.132 | 0.8 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | -6.803 | 1 | 1.846659 / 23.8 | element 4 |
| 9 | -370.128 | d9 | air |  |
| 10 | 10.398 | 2 | 1.583126 / 59.4 | element 5 |
| 11 | -19.026 | d11 | air | asphere |
| 12 | infinity | 3 | 1.51633 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.54126E-04 | 2.06088E-06 | -2.24736E-08 | 1.58114E-10 |
| 11 | 0 | 7.20047E-04 | -4.16218E-05 | 9.594E-06 | -6.33877E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 17.93 | mm | 0.0717 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  1: A4, A6, A8, A10).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
