# Zoom lens, 6 elements, 24 to 48 mm, f/4.3 to 8.6

- lens: US6384986B1/example-9
- source: US6384986B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 48
- f_number: 4.3 to 8.6
- half_field_deg: 35.7 to 19.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 3 aspheric surfaces. The focal length is 24 to 48 mm at f/4.3 to 8.6,
with a half field of 35.7 to 19.75 degrees. The table gives 3 positions.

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
| 1 | 24 | 4.3 | 35.7 | 5.6 | 6.238578 |
| 2 | 31.1 | not given | not given | 3.35 | 12.751781 |
| 3 | 48 | 8.6 | 19.75 | 0.69 | 28.130536 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.384 | 1.2 | 1.575006 / 41.5 | element 1 |
| 2 | 15.386 | 1.24 | air |  |
| 3 | -14.506 | 0.85 | 1.84666 / 23.8 | element 2 |
| 4 | -26.273 | 0.9 | air |  |
| 5 | infinity | 1.15 | air | stop |
| 6 | -31.831 | 1.4 | 1.58306 / 30.2 | element 3, asphere |
| 7 | -143.217 | 0.3 | air | asphere |
| 8 | 19.615 | 2.7 | 1.518229 / 59 | element 4 |
| 9 | -9.264 | d9 | air |  |
| 10 | -29.226 | 1.85 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -25.614 | 4.45 | air |  |
| 12 | -7.301 | 1.1 | 1.712995 / 53.9 | element 6 |
| 13 | -28.164 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.35466E-04 | -5.33741E-06 | 4.15846E-08 | -1.40359E-08 | 1.11433E-10 |
| 7 | 0 | 2.25815E-04 | 8.39612E-07 | 2.01894E-08 | -1.00922E-08 | 1.11433E-10 |
| 10 | 0 | 1.84318E-04 | -3.55273E-06 | 3.60674E-07 | -1.01797E-08 | 1.11433E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 31.1 | mm | 0.124 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
