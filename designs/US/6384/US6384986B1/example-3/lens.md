# Zoom lens, 6 elements, 36 to 70 mm, f/4.6 to 7

- lens: US6384986B1/example-3
- source: US6384986B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 70
- f_number: 4.6 to 7
- half_field_deg: 31.05 to 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 36 to 70 mm at f/4.6 to 7,
with a half field of 31.05 to 17.2 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 31.05 | 7.65 | 12.484298 |
| 2 | 45.6 | not given | not given | 5.17 | 21.216743 |
| 3 | 70 | 7 | 17.2 | 1.96 | 43.208032 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.792 | 2.3 | 1.51633 / 64.2 | element 1 |
| 2 | 53.872 | 0.7 | air |  |
| 3 | -26.228 | 1 | 1.834 / 37.2 | element 2 |
| 4 | 41.932 | 0.75 | air |  |
| 5 | -37.461 | 2 | 1.688931 / 31.1 | element 3 |
| 6 | -36.83 | 1.53 | air | asphere |
| 7 | 28.041 | 3.9 | 1.51633 / 64.2 | element 4 |
| 8 | -11.327 | 0.6 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -37.656 | 2.51 | 1.73077 / 40.6 | element 5, asphere |
| 11 | -23.953 | 4.13 | air |  |
| 12 | -8.822 | 1.2 | 1.712995 / 53.8 | element 6 |
| 13 | -46.093 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.53755E-04 | 1.21626E-06 | 2.30336E-08 | -3.18818E-15 |
| 10 | 0 | 7.59815E-05 | 3.10235E-07 | 7.51687E-09 | -1.01328E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 45.6 | mm | 0.182 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
