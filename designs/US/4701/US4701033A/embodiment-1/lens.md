# Zoom lens, 10 elements, 39 to 62 mm, f/3.6 to 4.2

- lens: US4701033A/embodiment-1
- source: US4701033A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 62
- f_number: 3.6 to 4.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable focal length lens system".
It has 10 elements with spherical surfaces only. The focal length is 39 to 62 mm at f/3.6 to 4.2.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 3.6 | not given | 2 | 5.87 | 15.158 | 7.263034 |
| 2 | 50 | 4.1 | not given | 7.109 | 4.265 | 8.813 | 15.212537 |
| 3 | 62 | 4.2 | not given | 13.059 | 3 | 3.028 | 22.26227 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.985 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 29.417 | 3.3 | 1.6968 / 56.47 | element 2 |
| 3 | 76.987 | 0.15 | air |  |
| 4 | 20.517 | 3.7 | 1.6968 / 56.47 | element 3 |
| 5 | 45.102 | d5 | air |  |
| 6 | -46.081 | 1.1 | 1.7425 / 52.51 | element 4 |
| 7 | 18.868 | 1.7 | 1.80518 / 25.43 | element 5 |
| 8 | 43.67 | d8 | air |  |
| 9 | 48.677 | 1.708 | 1.7725 / 49.77 | element 6 |
| 10 | -54.163 | 0.15 | air |  |
| 11 | 20.458 | 1.815 | 1.713 / 53.93 | element 7 |
| 12 | 122.565 | 0.36 | air |  |
| 13 | -84.395 | 1.603 | 1.80518 / 25.43 | element 8 |
| 14 | 23.349 | 2.523 | air |  |
| 15 | 57.734 | 2.576 | 1.66446 / 35.84 | element 9 |
| 16 | -37.964 | d16 | air |  |
| 17 | -18.162 | 2.5 | 1.6968 / 56.47 | element 10 |
| 18 | -69.675 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 62 | mm | 0.248 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed to the second lens unit. FIG. 1 shows it behind that unit,
  whose last surface is 8. The distance is not printed.
