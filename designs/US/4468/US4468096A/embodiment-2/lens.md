# Zoom lens, 13 elements, 80 to 195.201 mm, f/4

- lens: US4468096A/embodiment-2
- source: US4468096A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 195.201
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Four-group telephoto zoom lens". It has 13
elements with spherical surfaces only. The focal length is 80 to 195.201 mm at f/4. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 4 | not given | 3.183 | 30.583 | 16.385 | 42.743888 |
| 2 | 145.465 | 4 | not given | 33.774 | 13.759 | 2.617 | 42.744218 |
| 3 | 195.201 | 4 | not given | 43.299 | 0.977 | 5.874 | 42.745081 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.5 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 59 | 8.1 | 1.63854 / 55.5 | element 2 |
| 3 | -1028.518 | 0.1216 | air |  |
| 4 | 145 | 4 | 1.5168 / 64.1 | element 3 |
| 5 | 943.041 | d5 | air |  |
| 6 | -300 | 1 | 1.80218 / 44.7 | element 4 |
| 7 | 59 | 6.1 | 1.75692 / 31.7 | element 5 |
| 8 | -40 | 0.9 | 1.58913 / 61.2 | element 6 |
| 9 | 55.214 | 4.1 | air |  |
| 10 | -43.3 | 1.1 | 1.58913 / 61.2 | element 7 |
| 11 | 261.765 | d11 | air |  |
| 12 | 169 | 5.5 | 1.60311 / 60.7 | element 8 |
| 13 | -31.4 | 0.9 | 1.7552 / 27.6 | element 9 |
| 14 | -63.009 | d14 | air |  |
| 15 | 33.3 | 5.3 | 1.51009 / 63.4 | element 10 |
| 16 | 439.08 | 3 | air |  |
| 17 | -142.5 | 2 | 1.79504 / 28.6 | element 11 |
| 18 | -564.561 | 46.5 | air |  |
| 19 | -20.3 | 2.4 | 1.713 / 54 | element 12 |
| 20 | -31.167 | 0.2 | air |  |
| 21 | 57 | 5.3 | 1.54072 / 47.2 | element 13 |
| 22 | 349.164 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.743 | mm | 0.171 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 145.465 | mm | 0.582 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.743 | mm | 0.171 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 195.201 | mm | 0.781 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.743 | mm | 0.171 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
