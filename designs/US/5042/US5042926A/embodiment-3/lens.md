# Zoom lens, 11 elements, 30.943 to 101.998 mm, f/2.97 to 7.73

- lens: US5042926A/embodiment-3
- source: US5042926A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 30.943 to 101.998
- f_number: 2.97 to 7.73
- half_field_deg: 37 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens and focusing method". It has 11
elements and one aspheric surface. The focal length is 30.943 to 101.998 mm at f/2.97 to 7.73, with
a half field of 37 to 11.9 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 30.943 | 2.97 | 37 | 18.437 | 12.662 | 2.202097 |
| 2 | 36 | not given | not given | 13.228 | 12.265 | 4.669743 |
| 3 | 60.596 | not given | not given | 7.711 | 4.184 | 28.384637 |
| 4 | 101.998 | 7.73 | 11.9 | 0.728 | 1.076 | 58.457236 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63 | 1.6 | 1.6968 / 55.5 | element 1 |
| 2 | 21.715 | 1.3 | air |  |
| 3 | 23.58 | 3.4 | 1.64769 / 33.8 | element 2 |
| 4 | 192.9 | d4 | air |  |
| 5 | 23.584 | 3 | 1.6968 / 55.5 | element 3 |
| 6 | -46 | 1.2 | 1.84666 / 23.8 | element 4 |
| 7 | -107.601 | 1.7 | air |  |
| 8 | 17.151 | 2.2 | 1.58913 / 61.3 | element 5 |
| 9 | 91.075 | 0.9 | air |  |
| 10 | -58.315 | 4.2 | 1.834 / 37.3 | element 6 |
| 11 | 15.287 | 0.9 | air |  |
| 12 | 30.694 | 3.2 | 1.58913 / 61.3 | element 7 |
| 13 | -24.511 | d13 | air |  |
| 14 | -52.789 | 4 | 1.5927 / 35.5 | element 8 |
| 15 | -17.689 | 1.5 | air | asphere |
| 16 | -19.616 | 1.6 | 1.713 / 53.9 | element 9 |
| 17 | -78.448 | 4.6 | air |  |
| 18 | -16.143 | 1.4 | 1.7725 / 49.6 | element 10 |
| 19 | -80.432 | 3 | 1.72825 / 28.3 | element 11 |
| 20 | -33.488 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 15 | 0 | -3.56724E-09 | -2.80937E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.943 | mm | 0.124 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 60.596 | mm | 0.242 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 101.998 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
