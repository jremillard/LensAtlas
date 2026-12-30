# Projection zoom lens, 14 elements, 1 to 1.945 mm

- lens: US9069157B2/example-1
- source: US9069157B2
- example: Example 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.945
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection apparatus".
It has 14 elements with spherical surfaces only. The focal length is 1 to 1.945 mm. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0255 behind surface 22, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 0.21.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.0592 | 0.0941 | 1.0453 | 0.0435 | 0.0004654451 |
| 2 | 1.395 | not given | not given | 0.5055 | 0.0973 | 0.5462 | 0.0931 | 0.0004933149 |
| 3 | 1.945 | not given | not given | 1.0764 | 0.1201 | 0.0227 | 0.0228 | 0.0006624092 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1672 | 0.0483 | 1.8061 / 40.9 |  |
| 2 | 1.158 | 0.1835 | 1.60311 / 60.6 |  |
| 3 | 9.1711 | 0.0047 | air |  |
| 4 | 1.2095 | 0.168 | 1.48749 / 70.2 |  |
| 5 | 3.1021 | d5 | air |  |
| 6 | 26.8017 | 0.0389 | 1.7432 / 49.3 |  |
| 7 | 1.0484 | 0.0652 | air |  |
| 8 | -10.9389 | 0.0561 | 1.56732 / 42.8 |  |
| 9 | 0.8682 | d9 | air |  |
| 10 | 1.0919 | 0.0844 | 1.7552 / 27.5 |  |
| 11 | 8.4388 | d11 | air |  |
| 12 | 1.1362 | 0.0525 | 1.72825 / 28.5 |  |
| 13 | 0.8125 | 0.0908 | 1.48749 / 70.2 |  |
| 14 | -4.3691 | 0.0047 | air |  |
| 15 | 2.1082 | 0.0634 | 1.48749 / 70.2 |  |
| 16 | -2.5546 | d16 | air |  |
| 17 | 0.5143 | 0.0803 | 1.48749 / 70.2 |  |
| 18 | 1.6467 | 0.0331 | air |  |
| 19 | 6.2902 | 0.0701 | 1.72 / 50.2 |  |
| 20 | 1.0603 | 0.0138 | air |  |
| 21 | 0.3937 | 0.1184 | 1.69895 / 30.1 |  |
| 22 | 0.2937 | 0.0716 | air |  |
| 23 | 1.3748 | 0.0389 | 1.80518 / 25.4 |  |
| 24 | 0.4877 | 0.1265 | air |  |
| 25 | 0.7071 | 0.0701 | 1.713 / 53.9 |  |
| 26 | infinity | 0.6821 | air |  |
| 27 | infinity | 0.0467 | 1.50847 / 61.2 | plane plate |
| 28 | infinity | d28 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.395 | mm | 0.00558 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.945 | mm | 0.00778 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed distance of the exit pupil from the image, 0.987 at the first
  position. It belongs to the last lens group; with it the traced picture is sharp at every
  position. The maximum image height 0.21 is printed too (Ymax).
- The patent scales all lengths so that the focal length of the first position is 1.
- The largest image height is 0.210, the distance from the exit pupil to the image at the first
  position 0.987 (both printed).
- The table was read by an AI from the text of the patent and traced before it was taken.
