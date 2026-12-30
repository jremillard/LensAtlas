# Zoom lens, 14 elements, 80 to 200 mm, f/2.8

- lens: US4468097A/embodiment-1
- source: US4468097A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 200
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Four-group great aperture ratio zoom lens". It
has 14 elements with spherical surfaces only. The focal length is 80 to 200 mm at f/2.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 2.8 | not given | 4.2245 | 50.4264 | 25.317 | 39.497267 |
| 2 | 140 | 2.8 | not given | 51.0442 | 25.6447 | 3.279 | 39.49727 |
| 3 | 200 | 2.8 | not given | 69.772 | 0.863 | 9.3328 | 39.497345 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164 | 2.7 | 1.7552 / 27.6 | element 1 |
| 2 | 105.11 | 10.5 | 1.50032 / 82.3 | element 2 |
| 3 | -425.427 | 0.2 | air |  |
| 4 | 160 | 5 | 1.50032 / 82.3 | element 3 |
| 5 | 405.897 | d5 | air |  |
| 6 | -300 | 1.6 | 1.78797 / 47.5 | element 4 |
| 7 | 80.9 | 9 | 1.7552 / 27.6 | element 5 |
| 8 | -66.99 | 1.45 | 1.58144 / 40.8 | element 6 |
| 9 | 90 | 6.6 | air |  |
| 10 | -80 | 1.8 | 1.58913 / 61.2 | element 7 |
| 11 | 346.871 | d11 | air |  |
| 12 | 200 | 7 | 1.67025 / 57.6 | element 8 |
| 13 | -65.33 | 1.45 | 1.80518 / 25.4 | element 9 |
| 14 | -149.632 | d14 | air |  |
| 15 | 45.478 | 5.5 | 1.78797 / 47.5 | element 10 |
| 16 | 228.65 | 6 | air |  |
| 17 | -369.2 | 4.5 | 1.80411 / 46.4 | element 11 |
| 18 | -89.55 | 1.5 | air |  |
| 19 | -81.538 | 2 | 1.7552 / 27.6 | element 12 |
| 20 | 160.5 | 49.6 | air |  |
| 21 | -24.2 | 2.4 | 1.56965 / 49.4 | element 13 |
| 22 | -46.67 | 0.2 | air |  |
| 23 | 85 | 5 | 1.70154 / 41 | element 14 |
| 24 | -182.275 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.497 | mm | 0.158 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.497 | mm | 0.158 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.497 | mm | 0.158 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
