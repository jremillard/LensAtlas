# Zoom lens, 14 elements, 11.74 to 89.24 mm, f/1.6

- lens: US4591244A/embodiment-1
- source: US4591244A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.74 to 89.24
- f_number: 1.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 11.74 to 89.24 mm at f/1.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 11.74 | 1.6 | not given | 0.88454 | 41.96794 | 4.95355 | 20.322004 |
| 2 | 32.37 | 1.6 | not given | 25.76287 | 13.26234 | 8.78083 | 20.32203 |
| 3 | 89.24 | 1.6 | not given | 39.84595 | 3.25263 | 4.70745 | 20.321489 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.483 | 1.3 | 1.80499 / 25.32 | element 1 |
| 2 | 47 | 10.3 | 1.65102 / 58.55 | element 2 |
| 3 | -401.884 | 0.1 | air |  |
| 4 | 49.6 | 5.4 | 1.51754 / 64.13 | element 3 |
| 5 | 128.86745 | d5 | air |  |
| 6 | 89.827 | 1 | 1.71341 / 53.92 | element 4 |
| 7 | 15.4 | 5.81978 | air |  |
| 8 | -20.4 | 1 | 1.5892 / 61.18 | element 5 |
| 9 | 18 | 3.9 | 1.71736 / 29.48 | element 6 |
| 10 | -295.349 | d10 | air |  |
| 11 | -23.854 | 1 | 1.60427 / 60.55 | element 7 |
| 12 | -221.41758 | d12 | air |  |
| 13 | -156.355 | 3.8 | 1.713 / 53.97 | element 8 |
| 14 | -28.388 | 0.1 | air |  |
| 15 | 76.101 | 7.3 | 1.56384 / 60.82 | element 9 |
| 16 | -22.37 | 1 | 1.75692 / 31.7 | element 10 |
| 17 | -70.437 | 0.1 | air |  |
| 18 | 30.527 | 3.3 | 1.713 / 53.97 | element 11 |
| 19 | 91.6145 | 20.45445 | air |  |
| 20 | 80.913 | 1.2 | 1.80518 / 25.36 | element 12 |
| 21 | 18.378 | 4.2 | air |  |
| 22 | 29.728 | 3.5 | 1.51454 / 54.62 | element 13 |
| 23 | -98.097 | 0.1 | air |  |
| 24 | 30.184 | 3.5 | 1.51835 / 60.34 | element 14 |
| 25 | -87.0965 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.74 | mm | 0.047 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.3 | mm | 0.0812 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 32.37 | mm | 0.129 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.3 | mm | 0.0812 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 89.24 | mm | 0.357 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.3 | mm | 0.0812 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
