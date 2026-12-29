# Zoom lens, 10 elements, 100 to 190.975 mm, f/3.5

- lens: US4169660A/embodiment-4
- source: US4169660A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 190.975
- f_number: 3.5
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide-angle zoom lens system". It has 10 elements
with spherical surfaces only. The focal length is 100 to 190.975 mm at f/3.5, with a half field of
31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d19 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31 | 91.2871 | 120.820928 |
| 2 | 137.404 | 3.5 | not given | 39.2561 | 146.670061 |
| 3 | 190.975 | 3.5 | not given | 0.235 | 183.714184 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.236 | 19.4 | 1.60311 / 60.7 | element 1 |
| 2 | -2352.847 | 3.3 | air |  |
| 3 | 1956.251 | 4.2 | 1.6935 / 53.4 | element 2 |
| 4 | 67.296 | 18.9 | air |  |
| 5 | 578.411 | 8.3 | 1.71736 / 29.5 | element 3 |
| 6 | -1049.234 | 4.2 | 1.72 / 50.3 | element 4 |
| 7 | 154.167 | 17 | air |  |
| 8 | 99.498 | 10.8 | 1.61293 / 36.9 | element 5 |
| 9 | 197.219 | d9 | air |  |
| 10 | 169.87 | 12.5 | 1.52 / 70.1 | element 6 |
| 11 | -427.556 | 0.3 | air |  |
| 12 | 79.709 | 12.5 | 1.52 / 70.1 | element 7 |
| 13 | 337.201 | 0.3 | air |  |
| 14 | 55.199 | 12.5 | 1.52 / 70.1 | element 8 |
| 15 | 89.146 | 10.8 | air |  |
| 16 | 457.998 | 4.2 | 1.80518 / 25.5 | element 9 |
| 17 | 47.719 | 14.4 | air |  |
| 18 | 161.673 | 10.5 | 1.64831 / 33.8 | element 10 |
| 19 | -151.051 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 120.761 | mm | 0.483 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 137.404 | mm | 0.55 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 146.581 | mm | 0.586 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 190.975 | mm | 0.764 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 183.561 | mm | 0.734 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text says that embodiments 1 to 6 cover a half angle of 31 degrees at the shortest
  focal length.
