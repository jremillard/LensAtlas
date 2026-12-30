# Zoom lens, 11 elements, 4.75 to 31.9 mm, f/2.76 to 5.05

- lens: US7525737B2/embodiment-4
- source: US7525737B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 31.9
- f_number: 2.76 to 5.05
- half_field_deg: 35.2 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.75 to 31.9 mm at f/2.76 to
5.05, with a half field of 35.2 to 6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d10 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.76 | 35.2 | 0.4 | 16.25 | 3.74 | 1.4 | 2.309276 |
| 2 | 14.26 | not given | not given | 10.45 | 4.31 | 6.22 | 4.74 | 2.343561 |
| 3 | 31.9 | 5.05 | 6 | 16.83 | 1.78 | 17.57 | 2.17 | 2.417216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.549 | 1.3 | 1.84666 / 23.9 | element 1 |
| 2 | 16.876 | 5.2 | 1.772499 / 49.6 | element 2 |
| 3 | 117.826 | d3 | air |  |
| 4 | 28.203 | 0.9 | 1.882997 / 40.8 | element 3 |
| 5 | 6.613 | 3.51 | air |  |
| 6 | -33.688 | 0.7 | 1.834807 / 42.7 | element 4 |
| 7 | 10.601 | 1 | 1.6252 / 24.4 | element 5 |
| 8 | 19.81 | 0.88 | air | asphere |
| 9 | 12.014 | 1.6 | 1.92286 / 18.9 | element 6 |
| 10 | 28.372 | d10 | air |  |
| 11 | infinity | 0.65 | air | stop |
| 12 | 10.488 | 2 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -17.387 | 0.2 | air |  |
| 14 | 4.745 | 1.9 | 1.603112 / 60.6 | element 8 |
| 15 | 9.91 | 0.6 | 1.84666 / 23.9 | element 9 |
| 16 | 3.784 | 1 | air |  |
| 17 | -34.112 | 1.2 | 1.48749 / 70.2 | element 10 |
| 18 | -18.87 | d18 | air |  |
| 19 | 11.192 | 2.2 | 1.58913 / 61.1 | element 11 |
| 20 | 248.925 | d20 | air |  |
| 21 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 8.48623 | -5.26102E-05 | 2.18271E-07 | -4.17485E-08 |
| 12 | 3.33879 | -6.77299E-04 | -6.26025E-06 | -5.51804E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 14.26 | mm | 0.057 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 31.9 | mm | 0.128 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
