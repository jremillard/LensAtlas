# Zoom lens, 9 elements, 36.039 to 78.001 mm

- lens: US4911539A/embodiment-2
- source: US4911539A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.039 to 78.001
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 36.039 to 78.001 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.33 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 36.0388 | not given | not given | 10.3375 | 10.499345 |
| 2 | 53.9609 | not given | not given | 4.8675 | 28.379452 |
| 3 | 78.0008 | not given | not given | 1.4775 | 52.362449 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5 | 3 | 1.6516 / 58.5 | element 1 |
| 2 | 19.047 | 2.5 | air |  |
| 3 | -24.067 | 1.5 | 1.79668 / 45.4 | element 2 |
| 4 | 9.242 | 5 | 1.57501 / 41.5 | element 3 |
| 5 | -42.5 | 0.6 | air |  |
| 6 | 27 | 5.4 | 1.6968 / 55.6 | element 4 |
| 7 | -12.629 | 1.5 | 1.86074 / 23 | element 5 |
| 8 | -19.699 | 2.66 | air |  |
| 9 | -50 | 1.2 | 1.6727 / 32.2 | element 6 |
| 10 | -31.174 | d10 | air |  |
| 11 | -28.1 | 2.7 | 1.79504 / 28.6 | element 7 |
| 12 | -14 | 1.3 | air |  |
| 13 | -14 | 1.2 | 1.80384 / 33.9 | element 8 |
| 14 | -25.24 | 2.5 | air |  |
| 15 | -12.929 | 1.3 | 1.79668 / 45.4 | element 9 |
| 16 | -55.498 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0388 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.499 | mm | 0.042 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 53.9609 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.38 | mm | 0.114 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 78.0008 | mm | 0.312 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.364 | mm | 0.209 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the front and the rear part of the first lens group, so
  between surfaces 8 and 9, without a distance. The middle of the space is taken.
