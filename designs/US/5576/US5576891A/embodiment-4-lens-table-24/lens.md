# Zoom lens, 7 elements, 39.132 to 101.772 mm, f/4.6

- lens: US5576891A/embodiment-4-lens-table-24
- source: US5576891A
- example: Embodiment 4 lens table 24, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.132 to 101.772
- f_number: 4.6
- half_field_deg: 28.5 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
3 aspheric surfaces. The focal length is 39.132 to 101.772 mm at f/4.6, with a half field of 28.5 to
12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.132 | 4.6 | 28.5 | 15.64 | 6.988499 |
| 2 | 63.104 | not given | not given | 7.53 | 30.149537 |
| 3 | 101.772 | not given | 12 | 2.5 | 67.50929 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.467 | 2.24 | 1.56732 / 42.84 | element 1 |
| 2 | 58.122 | 1.27 | air |  |
| 3 | -17.648 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 15.043 | 0.1 | air |  |
| 5 | 14.122 | 4.08 | 1.58913 / 61.25 | element 3 |
| 6 | -19.856 | 1.62 | air |  |
| 7 | 100.2 | 2.94 | 1.58313 / 59.46 | element 4 |
| 8 | -19.697 | 0.5 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -110.33 | 3.12 | 1.702 / 40.2 | element 5, asphere |
| 11 | -23.73 | 2.92 | air | asphere |
| 12 | -13.632 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -342.932 | 2.43 | air |  |
| 14 | -25.042 | 1.8 | 1.48749 / 70.44 | element 7 |
| 15 | -49.937 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.68447 | 8.48262E-06 | 1.45104E-08 | 0 | 8.30577E-11 |
| 10 | -80.53784 | 1.51047E-05 | 2.25699E-07 | -1.88068E-09 | 2.59669E-12 |
| 11 | -0.06054 | -1.61761E-06 | 7.18922E-08 | -1.01346E-09 | -7.81925E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.132 | mm | 0.157 | printed | lens table of Embodiment 4 lens table 24 in text.md |
| f_2 | focal length | position 2 | 63.104 | mm | 0.252 | printed | lens table of Embodiment 4 lens table 24 in text.md |
| f_3 | focal length | position 3 | 101.772 | mm | 0.407 | printed | lens table of Embodiment 4 lens table 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
