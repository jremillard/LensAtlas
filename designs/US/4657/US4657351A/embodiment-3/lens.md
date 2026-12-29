# Zoom lens, 17 elements, 28.6 to 131 mm, f/4 to 4.5

- lens: US4657351A/embodiment-3
- source: US4657351A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 28.6 to 131
- f_number: 4 to 4.5
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "High magnification change rate zoom lens
system". It has 17 elements with spherical surfaces only. The focal length is 28.6 to 131 mm at f/4
to 4.5, with a half field of 35 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 28.6 | 4 | 35 | 0.54 | 16.36 | 21.52 | 39.146478 |
| 2 | 35 | not given | not given | 6.15 | 13.81 | 18.47 | 44.295323 |
| 3 | 50 | not given | not given | 15.07 | 10.03 | 13.31 | 53.096916 |
| 4 | 105 | not given | not given | 30.38 | 3.69 | 4.36 | 68.150775 |
| 5 | 131 | 4.5 | not given | 34.2 | 1.72 | 2.51 | 71.270659 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 600.64 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 90.92 | 2 | air |  |
| 3 | 150.49 | 7 | 1.77279 / 49.44 | element 2 |
| 4 | -150.92 | 0.1 | air |  |
| 5 | 43.22 | 5.2 | 1.713 / 53.97 | element 3 |
| 6 | 114.31 | d6 | air |  |
| 7 | 74.67 | 1 | 1.80411 / 46.43 | element 4 |
| 8 | 17.66 | 6 | air |  |
| 9 | -30.77 | 1 | 1.80411 / 46.43 | element 5 |
| 10 | 77 | 1 | air |  |
| 11 | 33.84 | 5 | 1.80518 / 25.36 | element 6 |
| 12 | -29.81 | 1 | 1.80411 / 46.43 | element 7 |
| 13 | 49.37 | d13 | air |  |
| 14 | 50.41 | 4.5 | 1.5168 / 64.12 | element 8 |
| 15 | -22.66 | 0.5 | air |  |
| 16 | -19.65 | 1.2 | 1.80518 / 25.36 | element 9 |
| 17 | -30.15 | 0.1 | air |  |
| 18 | 33.59 | 2.3 | 1.62041 / 60.29 | element 10 |
| 19 | 53.22 | d19 | air |  |
| 20 | 113.55 | 1.3 | 1.76684 / 46.76 | element 11 |
| 21 | 49.56 | 4.2 | 1.5168 / 64.12 | element 12 |
| 22 | -118.75 | 0.1 | air |  |
| 23 | 27.26 | 4.5 | 1.62041 / 60.29 | element 13 |
| 24 | infinity | 3 | air |  |
| 25 | -87.48 | 1 | 1.77279 / 49.44 | element 14 |
| 26 | 28.7 | 4.2 | air |  |
| 27 | -183.63 | 3.4 | 1.62041 / 60.29 | element 15 |
| 28 | -35.6 | 0.1 | air |  |
| 29 | 66.14 | 8 | 1.5168 / 64.12 | element 16 |
| 30 | -21.71 | 1 | 1.79631 / 40.98 | element 17 |
| 31 | -89.45 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.6 | mm | 0.114 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 105 | mm | 0.42 | printed | lens table of Embodiment 3 in text.md |
| f_5 | focal length | position 5 | 131 | mm | 0.524 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of 70 degrees or more at the wide end for the lenses of this
  invention, not for this table alone.
- Stop: the text says that it is in front of the third lens group. No distance is printed.
