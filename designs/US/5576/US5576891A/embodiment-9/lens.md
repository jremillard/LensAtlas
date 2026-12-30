# Zoom lens, 7 elements, 39.16 to 101.968 mm, f/4.5

- lens: US5576891A/embodiment-9
- source: US5576891A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.16 to 101.968
- f_number: 4.5
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements
with spherical surfaces only. The focal length is 39.16 to 101.968 mm at f/4.5, with a half field of
28.4 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.16 | 4.5 | 28.4 | 16.76 | 7.42191 |
| 2 | 63.172 | not given | not given | 7.96 | 32.611365 |
| 3 | 101.968 | not given | 12 | 2.5 | 73.307513 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.559 | 2.06 | 1.72336 / 37.27 | element 1 |
| 2 | 33.573 | 2.87 | air |  |
| 3 | -15.33 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 20.954 | 5 | 1.60978 / 55.95 | element 3 |
| 5 | -14.669 | 0.84 | air |  |
| 6 | 31.005 | 3.42 | 1.48749 / 70.44 | element 4 |
| 7 | -25.927 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -43.727 | 3.11 | 1.83821 / 35.31 | element 5 |
| 10 | -18.463 | 1.93 | air |  |
| 11 | -16.78 | 1.5 | 1.835 / 43 | element 6 |
| 12 | -113.762 | 3.58 | air |  |
| 13 | -15.868 | 1.5 | 1.48749 / 70.44 | element 7 |
| 14 | -39.754 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.16 | mm | 0.157 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 63.172 | mm | 0.253 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 101.968 | mm | 0.408 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
