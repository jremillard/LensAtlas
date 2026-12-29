# Zoom lens, 9 elements, 35.999 to 78.787 mm

- lens: US4911539A/embodiment-1
- source: US4911539A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.999 to 78.787
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 35.999 to 78.787 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.338 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 35.999 | not given | not given | 10.6909 | 9.482915 |
| 2 | 55.0001 | not given | not given | 4.7469 | 27.682138 |
| 3 | 78.7875 | not given | not given | 1.3469 | 50.468749 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18 | 3.3 | 1.6516 / 58.5 | element 1 |
| 2 | 29.267 | 2.2 | air |  |
| 3 | -25.5 | 2 | 1.79668 / 45.4 | element 2 |
| 4 | 9.905 | 5.8 | 1.57501 / 41.5 | element 3 |
| 5 | -58.688 | 0.6 | air |  |
| 6 | 27.9 | 4.5 | 1.6228 / 57 | element 4 |
| 7 | -11.991 | 1.7 | 1.86074 / 23 | element 5 |
| 8 | -17.72 | 2.676 | air |  |
| 9 | 162.888 | 1.2 | 1.6727 / 32.2 | element 6 |
| 10 | -162.888 | d10 | air |  |
| 11 | -40.075 | 2.7 | 1.79504 / 28.6 | element 7 |
| 12 | -16.369 | 1.7 | air |  |
| 13 | -15.785 | 1.2 | 1.80384 / 33.9 | element 8 |
| 14 | -37.369 | 2.3 | air |  |
| 15 | -14.355 | 1.3 | 1.79668 / 45.4 | element 9 |
| 16 | -67.702 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.999 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.483 | mm | 0.0379 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 55.0001 | mm | 0.22 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.6806 | mm | 0.111 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 78.7875 | mm | 0.315 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.46 | mm | 0.202 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the front and the rear part of the first lens group, so
  between surfaces 8 and 9, without a distance. The middle of the space is taken.
