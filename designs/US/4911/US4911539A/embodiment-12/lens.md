# Zoom lens, 9 elements, 35.999 to 78.789 mm, f/3.5 to 7.7

- lens: US4911539A/embodiment-12
- source: US4911539A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.999 to 78.789
- f_number: 3.5 to 7.7
- half_field_deg: 30.3 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 35.999 to 78.789 mm at f/3.5 to 7.7, with a half field of 30.3 to
15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 35.9993 | 3.5 | 30.3 | 11.9578 | 9.400833 |
| 2 | 55.0008 | not given | not given | 6.0138 | 27.59392 |
| 3 | 78.7888 | 7.7 | 15.4 | 2.6138 | 50.36913 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18 | 3.3 | 1.6228 / 57 | element 1 |
| 2 | 25.044 | 2.5 | air |  |
| 3 | -23 | 2.5 | 1.80411 / 46.4 | element 2 |
| 4 | 10.907 | 6 | 1.57501 / 41.5 | element 3 |
| 5 | -33.681 | 0.6 | air |  |
| 6 | 28.5 | 4.5 | 1.62041 / 60.3 | element 4 |
| 7 | -12.423 | 1.5 | 1.86074 / 23 | element 5 |
| 8 | -19.04 | 3.07 | air |  |
| 9 | -100 | 1.2 | 1.6727 / 32.2 | element 6 |
| 10 | -45.14 | d10 | air |  |
| 11 | -37.18 | 2.7 | 1.80384 / 33.9 | element 7 |
| 12 | -15.677 | 1.7 | air |  |
| 13 | -14.306 | 1.2 | 1.80411 / 46.4 | element 8 |
| 14 | -32.267 | 2.1 | air |  |
| 15 | -15.338 | 1.3 | 1.80411 / 46.4 | element 9 |
| 16 | -83.568 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9993 | mm | 0.144 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 55.0008 | mm | 0.22 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 78.7888 | mm | 0.315 | printed | lens table of Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.4053 | mm | 0.0376 | printed | lens table of Embodiment 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.6025 | mm | 0.11 | printed | lens table of Embodiment 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.3835 | mm | 0.202 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
