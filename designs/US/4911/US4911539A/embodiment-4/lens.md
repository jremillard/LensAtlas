# Zoom lens, 9 elements, 36 to 78.799 mm

- lens: US4911539A/embodiment-4
- source: US4911539A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 78.799
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 36 to 78.799 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.926 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 35.9998 | not given | not given | 5.9243 | 10.859509 |
| 2 | 53.9998 | not given | not given | 2.6187 | 25.429227 |
| 3 | 78.7987 | not given | not given | 0.5381 | 45.499654 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.343 | 2.7 | 1.6516 / 58.5 | element 1 |
| 2 | 30.263 | 1.8 | air |  |
| 3 | -18.779 | 1.65 | 1.80218 / 44.7 | element 2 |
| 4 | 9.787 | 4.8 | 1.57501 / 41.5 | element 3 |
| 5 | -30.259 | 0.5 | air |  |
| 6 | 27.754 | 3.7 | 1.62041 / 60.3 | element 4 |
| 7 | -10.643 | 1.4 | 1.86074 / 23 | element 5 |
| 8 | -15.594 | 3.852 | air |  |
| 9 | 134.506 | 1 | 1.66755 / 42 | element 6 |
| 10 | -115.821 | d10 | air |  |
| 11 | -45.76 | 1.5 | 1.79504 / 28.6 | element 7 |
| 12 | -15.977 | 1.45 | air |  |
| 13 | -16.241 | 0.85 | 1.80218 / 44.7 | element 8 |
| 14 | 778.318 | 3.5 | air |  |
| 15 | -10.384 | 0.9 | 1.79668 / 45.4 | element 9 |
| 16 | -24.006 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9998 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.86 | mm | 0.0434 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 53.9998 | mm | 0.216 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.431 | mm | 0.102 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 78.7987 | mm | 0.315 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.506 | mm | 0.182 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the front and the rear part of the first lens group, so
  between surfaces 8 and 9, without a distance. The middle of the space is taken.
