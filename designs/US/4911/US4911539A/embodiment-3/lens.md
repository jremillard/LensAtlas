# Zoom lens, 9 elements, 36.041 to 78.803 mm

- lens: US4911539A/embodiment-3
- source: US4911539A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.041 to 78.803
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Micro zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 36.041 to 78.803 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.8405 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 36.0415 | not given | not given | 11.5398 | 7.275326 |
| 2 | 55.0027 | not given | not given | 5.2098 | 24.265859 |
| 3 | 78.8034 | not given | not given | 1.5758 | 45.592577 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.383 | 2.6 | 1.62041 / 60.3 | element 1 |
| 2 | 31.532 | 2.3 | air |  |
| 3 | -21.529 | 3 | 1.80411 / 46.4 | element 2 |
| 4 | 12.819 | 4 | 1.54814 / 45.9 | element 3 |
| 5 | -25.178 | 1.3 | air |  |
| 6 | 31.724 | 4 | 1.51823 / 59 | element 4 |
| 7 | -11.5 | 1 | 1.7552 / 27.6 | element 5 |
| 8 | -16.367 | 3.681 | air |  |
| 9 | -100 | 2.5 | 1.67025 / 57.6 | element 6 |
| 10 | -45.539 | d10 | air |  |
| 11 | -100 | 3 | 1.7495 / 35.2 | element 7 |
| 12 | -17.438 | 0.5 | air |  |
| 13 | -20.581 | 1.2 | 1.80411 / 46.4 | element 8 |
| 14 | -167.872 | 4.5 | air |  |
| 15 | -14 | 1.3 | 1.80411 / 46.4 | element 9 |
| 16 | -60.141 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0415 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.277 | mm | 0.0291 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 55.0027 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.269 | mm | 0.0971 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 78.8034 | mm | 0.315 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.598 | mm | 0.182 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the front and the rear part of the first lens group, so
  between surfaces 8 and 9, without a distance. The middle of the space is taken.
