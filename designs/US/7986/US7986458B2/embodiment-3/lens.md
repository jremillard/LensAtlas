# Zoom lens, 14 elements, 1 to 10.933 mm, f/1.85 to 3.18

- lens: US7986458B2/embodiment-3
- source: US7986458B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10.933
- f_number: 1.85 to 3.18
- half_field_deg: 31.15 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 1 to 10.933 mm at f/1.85 to 3.18, with a half
field of 31.15 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 31.15 | 0.133 | 3.889 | 1.037 | 0.172 | 0.154801 |
| 2 | 5.582 | not given | not given | 2.991 | 1.031 | 0.301 | 0.907 | 0.154825 |
| 3 | 10.933 | 3.18 | 2.9 | 3.788 | 0.234 | 0.923 | 0.283 | 0.157254 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.585 | 0.172 | 1.847 / 23.8 | element 1 |
| 2 | 4.856 | 0.61 | 1.697 / 55.5 | element 2 |
| 3 | -23.38 | 0.029 | air |  |
| 4 | 4.561 | 0.377 | 1.883 / 40.8 | element 3 |
| 5 | 14.638 | d5 | air |  |
| 6 | 14.638 | 0.114 | 1.851 / 40.1 | element 4 |
| 7 | 1.537 | 0.406 | air | asphere |
| 8 | -1.854 | 0.146 | 1.806 / 40.7 | element 5 |
| 9 | 1.704 | 0.311 | 1.923 / 20.9 | element 6 |
| 10 | -13.905 | d10 | air |  |
| 11 | infinity | 0.301 | air | stop |
| 12 | 3.408 | 0.414 | 1.583 / 59.5 | element 7, asphere |
| 13 | -5.987 | d13 | air | asphere |
| 14 | 2.863 | 0.095 | 1.923 / 20.9 | element 8 |
| 15 | 1.789 | 0.48 | 1.592 / 67.1 | element 9 |
| 16 | -4.207 | d16 | air | asphere |
| 17 | -8.443 | 0.256 | 1.946 / 18 | element 10 |
| 18 | -1.874 | 0.095 | 1.847 / 23.8 | element 11 |
| 19 | 15.052 | 0.133 | 1.851 / 40.1 | element 12 |
| 20 | 2.768 | 0.381 | air | asphere |
| 21 | 12.657 | 0.53 | 1.694 / 53.2 | element 13, asphere |
| 22 | -1.746 | 0.105 | 1.847 / 23.8 | element 14 |
| 23 | -2.481 | 1.732 | air |  |
| 24 | infinity | 0.313 | 1.517 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 1.888E-03 | 1.104E-02 | 0 |
| 12 | 0 | -1.458E-02 | -1.071E-03 | -3.092E-03 |
| 13 | 0 | -2.996E-04 | -5.51E-05 | -3.283E-03 |
| 16 | 0 | 1.074E-02 | -2.967E-03 | 0 |
| 20 | 0 | -4.171E-03 | -2.22E-03 | 3.283E-03 |
| 21 | 0 | -2.057E-02 | -4.921E-03 | 3.972E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 5.582 | mm | 0.0223 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 10.933 | mm | 0.0437 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
