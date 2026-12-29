# Zoom lens, 11 elements, 39.4 to 101 mm, f/4.62 to 6.38

- lens: US5002373A/embodiment-1
- source: US5002373A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.4 to 101
- f_number: 4.62 to 6.38
- half_field_deg: 28.8 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system of inner focus type". It
has 11 elements with spherical surfaces only. The focal length is 39.4 to 101 mm at f/4.62 to 6.38,
with a half field of 28.8 to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 39.4 | 4.62 | 28.8 | 3.616 | 18.091 | 10.022609 |
| 2 | 63.3 | not given | not given | 11.47 | 9.229 | 28.970447 |
| 3 | 101 | 6.38 | 12.1 | 16.524 | 2.637 | 58.430183 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.7273 | 1.5 | 1.83687 / 37.16 | element 1 |
| 2 | 32.5385 | 1.1 | air |  |
| 3 | 43.184 | 3.48 | 1.61827 / 62.79 | element 2 |
| 4 | 357.2278 | 0.2 | air |  |
| 5 | 27.9438 | 5.2 | 1.51737 / 64.15 | element 3 |
| 6 | -95.941 | d6 | air |  |
| 7 | -33.4809 | 1.3 | 1.7745 / 49.66 | element 4 |
| 8 | 21.53 | 0.8 | air |  |
| 9 | 26.1781 | 2.51 | 1.80918 / 25.43 | element 5 |
| 10 | -858.4002 | 8.2359 | air |  |
| 11 | infinity | 3.5 | air | stop |
| 12 | -138.7143 | 2.8 | 1.62222 / 36.25 | element 6 |
| 13 | -29.6192 | 0.1 | air |  |
| 14 | 26.6609 | 4 | 1.59047 / 53.2 | element 7 |
| 15 | -27.7217 | 1.15 | air |  |
| 16 | -20.0698 | 1.62 | 1.74332 / 28.29 | element 8 |
| 17 | 28.4569 | 2.37 | air |  |
| 18 | 49.8487 | 3.285 | 1.56989 / 63.16 | element 9 |
| 19 | -19.9741 | d19 | air |  |
| 20 | -32.3382 | 3.297 | 1.78859 / 25.68 | element 10 |
| 21 | -18.0269 | 1.5068 | air |  |
| 22 | -17.1137 | 1.6 | 1.7745 / 49.66 | element 11 |
| 23 | 125.4252 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.4 | mm | 0.158 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 63.3 | mm | 0.253 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
