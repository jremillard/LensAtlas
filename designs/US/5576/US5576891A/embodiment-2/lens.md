# Zoom lens, 7 elements, 39.165 to 102.049 mm, f/4.6

- lens: US5576891A/embodiment-2
- source: US5576891A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.165 to 102.049
- f_number: 4.6
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements
with spherical surfaces only. The focal length is 39.165 to 102.049 mm at f/4.6, with a half field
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
| 1 | 39.165 | 4.6 | 28.3 | 16.54 | 7.517041 |
| 2 | 63.222 | not given | not given | 7.87 | 32.352236 |
| 3 | 102.049 | not given | 12 | 2.5 | 72.432947 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.431 | 2.05 | 1.8061 / 40.73 | element 1 |
| 2 | 38.579 | 2.43 | air |  |
| 3 | -16.314 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 21.365 | 0.12 | air |  |
| 5 | 22.259 | 5 | 1.56883 / 56.04 | element 3 |
| 6 | -14.896 | 0.98 | air |  |
| 7 | 35.352 | 3.42 | 1.48749 / 70.44 | element 4 |
| 8 | -23.437 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -59.076 | 3.26 | 1.834 / 37.34 | element 5 |
| 11 | -18.91 | 1.67 | air |  |
| 12 | -17.007 | 1.5 | 1.835 / 42.98 | element 6 |
| 13 | -297.004 | 3.72 | air |  |
| 14 | -16.04 | 1.5 | 1.48749 / 70.44 | element 7 |
| 15 | -42.194 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.165 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 63.222 | mm | 0.253 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102.049 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
