# Zoom lens, 10 elements, 2.9 to 62.6 mm, f/1.85 to 3.68

- lens: US6972909B2/embodiment-2
- source: US6972909B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.9 to 62.6
- f_number: 1.85 to 3.68
- half_field_deg: 26.55 to 1.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 2 aspheric surfaces. The focal length is 2.9 to 62.6 mm at f/1.85
to 3.68, with a half field of 26.55 to 1.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 2.9 | 1.85 | 26.55 | 0.66 | 18.64 | 8.06 | 3.305363 |
| 2 | 18.23 | not given | not given | 13.48 | 5.81 | 4.48 | 6.89125 |
| 3 | 62.6 | 3.68 | 1.55 | 17.1 | 2.19 | 10.07 | 1.300494 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.936 | 0.99 | 1.84666 / 23.9 | element 1 |
| 2 | 18.442 | 3.5 | 1.603112 / 60.6 | element 2 |
| 3 | -228.46 | 0.15 | air |  |
| 4 | 16.847 | 2.35 | 1.696797 / 55.5 | element 3 |
| 5 | 44.802 | d5 | air |  |
| 6 | 38.218 | 0.65 | 1.834 / 37.2 | element 4 |
| 7 | 4.093 | 1.57 | air |  |
| 8 | -9.38 | 0.6 | 1.696797 / 55.5 | element 5 |
| 9 | 9.58 | 0.9 | air |  |
| 10 | 10.26 | 1.5 | 1.92286 / 18.9 | element 6 |
| 11 | 77.484 | d11 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 7.139 | 3.5 | 1.5247 / 56.2 | element 7, asphere |
| 14 | -18.753 | 0.13 | air | asphere |
| 15 | 8.945 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 5.811 | d16 | air |  |
| 17 | 9.307 | 2.8 | 1.51633 / 64.1 | element 9 |
| 18 | -5.612 | 0.55 | 1.805181 / 25.4 | element 10 |
| 19 | -10.444 | 2 | air |  |
| 20 | infinity | 2.92 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | -2.73676 | 6.42726E-04 | -2.08804E-05 | -6.98888E-07 | 6.82311E-08 | -2.47029E-09 |
| 14 | -3.23379 | 2.4815E-04 | -3.91968E-05 | 1.06317E-06 | 1.98508E-10 | -1.45553E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.9 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 18.23 | mm | 0.0729 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 62.6 | mm | 0.25 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
