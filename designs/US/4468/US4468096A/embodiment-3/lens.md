# Zoom lens, 14 elements, 71.8 to 204 mm, f/4

- lens: US4468096A/embodiment-3
- source: US4468096A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.8 to 204
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Four-group telephoto zoom lens". It has 14
elements with spherical surfaces only. The focal length is 71.8 to 204 mm at f/4. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 71.8 | 4 | not given | 2.418 | 30.615 | 20.115 | 40.034694 |
| 2 | 145 | 4 | not given | 36.218 | 14.033 | 2.897 | 40.033735 |
| 3 | 204 | 4 | not given | 45.806 | 0.668 | 6.674 | 40.033808 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.5 | 1.6 | 1.80518 / 25.4 | element 1 |
| 2 | 65 | 9.5 | 1.44679 / 90.8 | element 2 |
| 3 | -239.12 | 0.1 | air |  |
| 4 | 86.988 | 4.5 | 1.4645 / 65.8 | element 3 |
| 5 | 287.046 | d5 | air |  |
| 6 | -264.85 | 0.9 | 1.78797 / 47.5 | element 4 |
| 7 | 46.8 | 6.5 | 1.75692 / 31.7 | element 5 |
| 8 | -40.029 | 0.9 | 1.58913 / 61.2 | element 6 |
| 9 | 43.15 | 4.8 | air |  |
| 10 | -40 | 1 | 1.6516 / 58.5 | element 7 |
| 11 | -1435.334 | d11 | air |  |
| 12 | 130 | 5.5 | 1.56384 / 60.8 | element 8 |
| 13 | -28.8 | 0.9 | 1.80518 / 25.4 | element 9 |
| 14 | -51.115 | d14 | air |  |
| 15 | 33.6 | 5.1 | 1.62041 / 60.4 | element 10 |
| 16 | 120 | 4 | air |  |
| 17 | -249.756 | 2 | 1.79504 / 28.6 | element 11 |
| 18 | -6606.577 | 36.5 | air |  |
| 19 | 118.3 | 3 | 1.51454 / 54.6 | element 12 |
| 20 | -189.871 | 4 | air |  |
| 21 | -23.2 | 2.3 | 1.80411 / 46.4 | element 13 |
| 22 | -61.32 | 0.1 | air |  |
| 23 | 58 | 4 | 1.60342 / 38.1 | element 14 |
| 24 | 455.664 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.8 | mm | 0.287 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.035 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 145 | mm | 0.58 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.035 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 204 | mm | 0.816 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.035 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
