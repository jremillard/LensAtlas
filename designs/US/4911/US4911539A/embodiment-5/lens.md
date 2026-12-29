# Zoom lens, 9 elements, 36 to 78.8 mm

- lens: US4911539A/embodiment-5
- source: US4911539A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 78.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 36 to 78.8 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.127 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | not given | not given | 15.4856 | 4.468188 |
| 2 | 54.0001 | not given | not given | 6.5967 | 23.667673 |
| 3 | 78.8 | not given | not given | 1.0017 | 50.120129 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.349 | 3.8 | 1.6516 / 58.5 | element 1 |
| 2 | 32.866 | 2.4 | air |  |
| 3 | -32.102 | 2.35 | 1.79668 / 45.4 | element 2 |
| 4 | 9.618 | 6.9 | 1.57501 / 41.5 | element 3 |
| 5 | -110.913 | 0.7 | air |  |
| 6 | 36.971 | 4 | 1.6516 / 58.5 | element 4 |
| 7 | -13.901 | 2 | 1.86074 / 23 | element 5 |
| 8 | -18.823 | 2.254 | air |  |
| 9 | 93.159 | 1 | 1.75692 / 31.7 | element 6 |
| 10 | 163.432 | d10 | air |  |
| 11 | -30.371 | 2.5 | 1.80384 / 33.9 | element 7 |
| 12 | -17.423 | 1.8 | air |  |
| 13 | -18.902 | 1.2 | 1.80384 / 33.9 | element 8 |
| 14 | -44.273 | 5 | air |  |
| 15 | -16.123 | 1.2 | 1.7481 / 52.3 | element 9 |
| 16 | -41.624 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.469 | mm | 0.018 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 54.0001 | mm | 0.216 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.669 | mm | 0.0947 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 78.8 | mm | 0.315 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.122 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the front and the rear part of the first lens group, so
  between surfaces 8 and 9, without a distance. The middle of the space is taken.
