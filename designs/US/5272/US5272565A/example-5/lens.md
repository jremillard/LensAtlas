# Zoom lens, 13 elements, 36 to 131 mm, f/4.6 to 5.84

- lens: US5272565A/example-5
- source: US5272565A
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.6 to 5.84
- half_field_deg: 31 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 36 to 131 mm at f/4.6 to 5.84, with a
half field of 31 to 9.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d23 | d29 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 31 | 1.2 | 18.886 | 4.197466 |
| 2 | 68.7 | 5.2 | 17.48 | 22.4 | 8.444 | 24.724484 |
| 3 | 131 | 5.84 | 9.38 | 37.06 | 1.253 | 60.691593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -114.2995 | 2.351 | 1.834 / 37.16 | element 1 |
| 2 | 59.1085 | 2.6106 | air |  |
| 3 | 61.3886 | 5 | 1.60311 / 60.7 | element 2 |
| 4 | -105.1551 | 0.1804 | air |  |
| 5 | 68.3659 | 5 | 1.58913 / 61.18 | element 3 |
| 6 | -212.4572 | d6 | air |  |
| 7 | -120.4624 | 1.2 | 1.7725 / 49.66 | element 4 |
| 8 | 24.6473 | 0.5 | air |  |
| 9 | 25.6237 | 3.7799 | 1.84666 / 23.78 | element 5 |
| 10 | 149.7744 | 1 | air |  |
| 11 | infinity | 22 | 1.51633 / 64.15 |  |
| 12 | infinity | 1 | air |  |
| 13 | infinity | 3 | air | stop |
| 14 | 35.6829 | 3 | 1.58913 / 61.18 | element 6 |
| 15 | -52.6212 | 1 | air |  |
| 16 | -23.1055 | 1.5 | 1.84666 / 23.88 | element 7 |
| 17 | -79.9297 | 2.9179 | air |  |
| 18 | -532.7957 | 1.5 | 1.84666 / 23.88 | element 8 |
| 19 | 57.0737 | 1 | air |  |
| 20 | -224.2628 | 2.5575 | 1.66672 / 48.32 | element 9 |
| 21 | -31.2066 | 0.1 | air |  |
| 22 | 82.3983 | 3.5 | 1.60729 / 49.19 | element 10 |
| 23 | -32.2539 | d23 | air |  |
| 24 | -208.5758 | 4.5 | 1.80518 / 25.43 | element 11 |
| 25 | -33.5853 | 0.1 | air |  |
| 26 | -62.7615 | 1.8803 | 1.7725 / 49.66 | element 12 |
| 27 | 111.4715 | 6.8745 | air |  |
| 28 | -19.7307 | 2.0501 | 1.7725 / 49.66 | element 13 |
| 29 | -340.4524 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 68.7 | mm | 0.275 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 5 in text.md |
| bf_1 | back focus | position 1 | 4.196 | mm | 0.018 | printed | lens table of Example 5 in text.md |
| bf_2 | back focus | position 2 | 24.72 | mm | 0.0989 | printed | lens table of Example 5 in text.md |
| bf_3 | back focus | position 3 | 60.682 | mm | 0.243 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent calls the variable space behind surface 23 d29 in the table of zooming spaces.
