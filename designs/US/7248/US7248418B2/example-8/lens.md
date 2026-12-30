# Zoom lens, 6 elements, 5.92 to 11.85 mm, f/2.62 to 5

- lens: US7248418B2/example-8
- source: US7248418B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.92 to 11.85
- f_number: 2.62 to 5
- half_field_deg: 26.85 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 6 elements and 4 aspheric surfaces. The focal length is 5.92 to 11.85 mm
at f/2.62 to 5, with a half field of 26.85 to 14.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.92 | 2.62 | 26.85 | 6.18 | 3.24 | 1 | 0.601819 |
| 2 | 8.29 | not given | not given | 4.27 | 1.65 | 4.49 | 0.60869 |
| 3 | 11.85 | 5 | 14.2 | 0.5 | 0.49 | 9.44 | 0.582917 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.211 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 6.127 | 2.5 | air |  |
| 3 | infinity | 7.5 | 1.49171 / 57.4 |  |
| 4 | infinity | 1 | 1.49171 / 57.4 | element 2 |
| 5 | -14.152 | d5 | air | asphere |
| 6 | infinity | 0.7 | air | stop |
| 7 | 4.089 | 1.7 | 1.51633 / 64.1 | element 3 |
| 8 | 4.539 | 0.3 | air |  |
| 9 | 15.349 | 2.5 | 1.84666 / 23.8 | element 4 |
| 10 | 6.833 | 0.47 | air |  |
| 11 | 5.404 | 1.8 | 1.583126 / 59.4 | element 5, asphere |
| 12 | -5.275 | d12 | air | asphere |
| 13 | 54.937 | 0.8 | 1.806098 / 40.9 | element 6 |
| 14 | 5.259 | d14 | air | asphere |
| 15 | infinity | 0.6 | 1.806098 / 40.9 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.45148 | -1.03381E-04 | 1.84803E-05 | -1.44811E-06 | 3.64019E-08 |
| 11 | -6.2693 | -8.07681E-04 | -6.45572E-04 | -1.0887E-04 | -2.14301E-05 |
| 12 | 2.14224 | 1.16212E-03 | -5.93987E-04 | 7.89318E-06 | -1.3765E-05 |
| 14 | 2.20048 | -2.68794E-03 | -1.97216E-04 | 7.61739E-05 | -9.79035E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.92 | mm | 0.0237 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 8.29 | mm | 0.0332 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 11.85 | mm | 0.0474 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
