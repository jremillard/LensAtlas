# Zoom lens, 15 elements, 24.702 to 107.004 mm, f/3.6 to 5.7

- lens: US5606459A/embodiment-1
- source: US5606459A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.702 to 107.004
- f_number: 3.6 to 5.7
- half_field_deg: 42.19 to 11.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High magnification zoom lens". It has 15 elements
and one aspheric surface. The focal length is 24.702 to 107.004 mm at f/3.6 to 5.7, with a half
field of 42.19 to 11.41 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.7021 | 3.6 | 42.19 | 1.2 | 2.3658 | 16.1207 | 11.6342 | 2.0064 | 37.99864 |
| 2 | 49.9672 | not given | not given | 14.0258 | 5.2196 | 7.125 | 6.5811 | 3.4616 | 60.19268 |
| 3 | 107.0044 | 5.7 | 11.41 | 31.8884 | 4.3529 | 2.5471 | 3.7159 | 5.3233 | 73.46787 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.167 | 1.7 | 1.80458 / 25.5 | element 1 |
| 2 | 50.917 | 9.5 | 1.5186 / 69.9 | element 2 |
| 3 | -50919.199 | 0.1 | air |  |
| 4 | 46.295 | 5.5 | 1.7481 / 52.3 | element 3 |
| 5 | 111.67 | d5 | air |  |
| 6 | 291.734 | 1.3 | 1.78797 / 47.5 | element 4, asphere |
| 7 | 14.339 | 5 | air |  |
| 8 | -911.74 | 2 | 1.78797 / 47.5 | element 5 |
| 9 | 16.815 | 4.4 | 1.64831 / 33.7 | element 6 |
| 10 | -64.186 | d10 | air |  |
| 11 | -24.775 | 1.3 | 1.7481 / 52.3 | element 7 |
| 12 | 29.316 | 2.6 | 1.80458 / 25.5 | element 8 |
| 13 | -135.743 | d13 | air |  |
| 14 | 44.43 | 3.5 | 1.51835 / 60.3 | element 9 |
| 15 | -40.585 | 0.1 | air |  |
| 16 | 25.006 | 5 | 1.51454 / 54.6 | element 10 |
| 17 | -27.537 | 1.5 | 1.80384 / 33.9 | element 11 |
| 18 | 196.54 | d18 | air |  |
| 19 | 45.381 | 4 | 1.5168 / 64.1 | element 12 |
| 20 | -40.087 | 0.5 | air |  |
| 21 | -721.357 | 2.1 | 1.79504 / 28.6 | element 13 |
| 22 | 14.841 | 8 | 1.61293 / 37 | element 14 |
| 23 | -33.726 | d23 | air |  |
| 24 | -16.321 | 1.5 | 1.78797 / 47.5 | element 15 |
| 25 | -28.703 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.181E-05 | -7.03E-09 | -1.02E-10 | 2.891E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7021 | mm | 0.0988 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 49.9672 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 107.0044 | mm | 0.428 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9994 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.1937 | mm | 0.241 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.4684 | mm | 0.294 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands between the third and the fourth lens group. It does not say at what distance, so
  surface 14 next to it is used.
