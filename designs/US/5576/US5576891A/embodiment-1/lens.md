# Zoom lens, 7 elements, 39.176 to 102.043 mm, f/4.6

- lens: US5576891A/embodiment-1
- source: US5576891A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.176 to 102.043
- f_number: 4.6
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements
with spherical surfaces only. The focal length is 39.176 to 102.043 mm at f/4.6, with a half field
of 28.3 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.176 | 4.6 | 28.3 | 17 | 7.229472 |
| 2 | 63.214 | not given | not given | 8.05 | 32.84589 |
| 3 | 102.043 | not given | 12 | 2.5 | 74.222675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.783 | 2.08 | 1.73011 / 39.01 | element 1 |
| 2 | 39.742 | 3.2 | air |  |
| 3 | -14.985 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 21.145 | 0.11 | air |  |
| 5 | 21.804 | 5 | 1.60053 / 57.12 | element 3 |
| 6 | -14.639 | 0.14 | air |  |
| 7 | 34.234 | 3.47 | 1.48749 / 70.44 | element 4 |
| 8 | -23.199 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -43.387 | 3.07 | 1.8331 / 34.44 | element 5 |
| 11 | -18.838 | 2.1 | air |  |
| 12 | -16.695 | 1.5 | 1.82123 / 44.23 | element 6 |
| 13 | -160.834 | 3.59 | air |  |
| 14 | -16.807 | 1.5 | 1.48749 / 70.44 | element 7 |
| 15 | -35.368 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.176 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 63.214 | mm | 0.253 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102.043 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
