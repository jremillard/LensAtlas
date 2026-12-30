# Zoom lens, 11 elements, 1 to 1.456 mm

- lens: US4170402A/embodiment-4
- source: US4170402A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.456
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Very compact wide-angle zoom lens system".
It has 11 elements with spherical surfaces only. The focal length is 1 to 1.456 mm. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d19 |
|---|---|---|---|---|
| 1 | 1 | 1.1828 | 0.0322 | 1.530558 |
| 2 | 1.456 | 0.4084 | 0.0846 | 1.932922 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7119 | 0.0817 | 1.713 / 53.9 | element 1 |
| 2 | 1.2463 | 0.3876 | air |  |
| 3 | -37.0068 | 0.2185 | 1.80518 / 25.4 | element 2 |
| 4 | -2.6686 | 0.0613 | 1.50137 / 56.4 | element 3 |
| 5 | 1.3744 | d5 | air |  |
| 6 | 3.0705 | 0.4624 | 1.68893 / 31.1 | element 4 |
| 7 | 0.9025 | 0.364 | 1.6516 / 58.7 | element 5 |
| 8 | -1.6293 | 0.0041 | air |  |
| 9 | 1.3059 | 0.0874 | 1.72342 / 38 | element 6 |
| 10 | 0.6312 | d10 | air |  |
| 11 | 0.6471 | 0.1144 | 1.7859 / 44.1 | element 7 |
| 12 | 3.6198 | 0.0609 | air |  |
| 13 | -1.0349 | 0.0408 | 1.697 / 48.5 | element 8 |
| 14 | 1.8342 | 0.2749 | 1.64769 / 33.8 | element 9 |
| 15 | -1.2644 | 0.1156 | air |  |
| 16 | 4.3007 | 0.0613 | 1.78472 / 25.7 | element 10 |
| 17 | 0.9236 | 0.0613 | air |  |
| 18 | -10.0803 | 0.1021 | 1.618 / 63.38 | element 11 |
| 19 | -0.8906 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 1.456 | mm | 0.00582 | printed | Embodiment 4 in text.md |
| f_I | focal length of surfaces 1 to 5 |  | -1.6232 | mm | 0.00649 | printed | f_1 below the table, text.md |
| f_II | focal length of surfaces 6 to 10, first position |  | 13.3582 | mm | 0.0534 | printed | f_2 below the table, text.md |
| f_III | focal length of the last lens group |  | 1.3062 | mm | 0.00522 | printed | f_3 below the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: space 10 at the first position is printed as 0.322 and taken as 0.0322. With
  it the focal length is exactly 1.000, as printed; with 0.322 it is 0.889.
- The table was read by an AI from the text of the patent and traced before it was taken.
