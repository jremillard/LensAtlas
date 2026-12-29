# Zoom lens, 11 elements, 39 to 62 mm, f/3.6 to 4.1

- lens: US4701033A/embodiment-4
- source: US4701033A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 62
- f_number: 3.6 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable focal length lens system".
It has 11 elements with spherical surfaces only. The focal length is 39 to 62 mm at f/3.6 to 4.1.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 3.6 | not given | 1 | 5.469 | 14.831 | 6.082693 |
| 2 | 50 | 4 | not given | 6.037 | 4.028 | 8.572 | 13.785277 |
| 3 | 62 | 4.1 | not given | 11.986 | 3 | 3 | 20.386667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.653 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 20.233 | 4.129 | 1.6968 / 56.47 | element 2 |
| 3 | 33.821 | 0.15 | air |  |
| 4 | 21.712 | 3.877 | 1.6968 / 56.47 | element 3 |
| 5 | 48.983 | d5 | air |  |
| 6 | 58.111 | 1 | 1.7725 / 49.77 | element 4 |
| 7 | 43.938 | 1 | air |  |
| 8 | -45.915 | 1 | 1.7725 / 49.77 | element 5 |
| 9 | 21.858 | 1.8 | 1.75 / 25.14 | element 6 |
| 10 | 82.93 | d10 | air |  |
| 11 | 43.53 | 1.916 | 1.7725 / 49.77 | element 7 |
| 12 | -61.814 | 0.15 | air |  |
| 13 | 19.737 | 2.1 | 1.713 / 53.93 | element 8 |
| 14 | 117.311 | 0.5 | air |  |
| 15 | -66.503 | 1.788 | 1.80518 / 25.43 | element 9 |
| 16 | 22.313 | 2.2 | air |  |
| 17 | 60.292 | 2.787 | 1.67339 / 29.25 | element 10 |
| 18 | -31.22 | d18 | air |  |
| 19 | -18.42 | 2.5 | 1.7725 / 49.77 | element 11 |
| 20 | -59.178 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 62 | mm | 0.248 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed to the second lens unit. FIG. 1 shows it behind that unit,
  whose last surface is 10. The distance is not printed.
