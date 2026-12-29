# Zoom lens, 6 elements, 24 to 50 mm, f/4.3 to 8.95

- lens: US6384986B1/example-10
- source: US6384986B1
- example: Example 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 50
- f_number: 4.3 to 8.95
- half_field_deg: 35.7 to 19.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 3 aspheric surfaces. The focal length is 24 to 50 mm at f/4.3 to 8.95,
with a half field of 35.7 to 19.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 24 | 4.3 | 35.7 | 5.89 | 6.334985 |
| 2 | 31.7 | not given | not given | 3.47 | 13.463706 |
| 3 | 50 | 8.95 | 19.05 | 0.71 | 30.367266 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.457 | 1.2 | 1.575006 / 41.5 | element 1 |
| 2 | 13.981 | 1.32 | air |  |
| 3 | -14.16 | 0.9 | 1.84666 / 23.8 | element 2 |
| 4 | -22.659 | 0.9 | air |  |
| 5 | infinity | 1.15 | air | stop |
| 6 | -30.169 | 1.3 | 1.58306 / 30.2 | element 3, asphere |
| 7 | -595.838 | 0.3 | air |  |
| 8 | 20.992 | 2.65 | 1.518229 / 59 | element 4 |
| 9 | -8.523 | d9 | air |  |
| 10 | -30.235 | 1.85 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -26.326 | 4.43 | air | asphere |
| 12 | -7.275 | 1.1 | 1.712995 / 53.9 | element 6 |
| 13 | -26.913 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -4.48262E-04 | -9.59126E-06 | 8.0297E-08 | -9.62809E-09 | 0 |
| 10 | 0 | 1.80532E-04 | -1.82433E-06 | 3.37083E-07 | -1.01739E-08 | 1.10595E-10 |
| 11 | 0 | 4.20455E-06 | 7.38218E-07 | 5.30286E-09 | 6.49093E-11 | -4.3107E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 31.7 | mm | 0.127 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
