# Projection zoom lens, 14 elements, 1 to 2 mm

- lens: US9069157B2/example-6
- source: US9069157B2
- example: Example 6, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection apparatus".
It has 14 elements with spherical surfaces only. The focal length is 1 to 2 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0358 behind surface 17, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 0.211.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.0475 | 0.0915 | 1.1259 | 0.0812 | 0.0007551193 |
| 2 | 1.414 | not given | not given | 0.5584 | 0.1009 | 0.6033 | 0.0836 | 0.000572872 |
| 3 | 2 | not given | not given | 1.0962 | 0.129 | 0.0572 | 0.0638 | 0.0004066361 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1667 | 0.0484 | 1.8044 / 39.6 |  |
| 2 | 0.9901 | 0.2014 | 1.62299 / 58.2 |  |
| 3 | 5.3427 | 0.0047 | air |  |
| 4 | 1.0698 | 0.14 | 1.48749 / 70.2 |  |
| 5 | 1.8177 | d5 | air |  |
| 6 | 3.1758 | 0.039 | 1.7432 / 49.3 |  |
| 7 | 1.0562 | 0.0885 | air |  |
| 8 | -3.2217 | 0.0562 | 1.56732 / 42.8 |  |
| 9 | 0.7381 | d9 | air |  |
| 10 | 0.9637 | 0.0779 | 1.7552 / 27.5 |  |
| 11 | 5.0182 | d11 | air |  |
| 12 | 0.8226 | 0.0526 | 1.72825 / 28.5 |  |
| 13 | 0.6002 | 0.1314 | 1.48749 / 70.2 |  |
| 14 | -1.1992 | 0.0047 | air |  |
| 15 | 0.5072 | 0.0898 | 1.48749 / 70.2 |  |
| 16 | 4.0537 | d16 | air |  |
| 17 | -1.4134 | 0.0468 | 1.804 / 46.6 |  |
| 18 | 25.3845 | 0.0638 | air |  |
| 19 | -0.6841 | 0.039 | 1.60342 / 38.0 |  |
| 20 | -0.6219 | 0.0173 | air |  |
| 21 | 0.4732 | 0.0717 | 1.80518 / 25.4 |  |
| 22 | 0.298 | 0.0396 | air |  |
| 23 | 8.9972 | 0.039 | 1.65844 / 50.9 |  |
| 24 | 0.4593 | 0.0396 | air |  |
| 25 | 0.486 | 0.0605 | 1.713 / 53.9 |  |
| 26 | -709196.4 | 0.6627 | air |  |
| 27 | infinity | 0.0468 | 1.50847 / 61.2 | plane plate |
| 28 | infinity | d28 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 6 |
| f_2 | focal length | position 2 | 1.414 | mm | 0.00566 | printed | Table 6 |
| f_3 | focal length | position 3 | 2 | mm | 0.008 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed distance of the exit pupil from the image, 0.989 at the first
  position. It belongs to the last lens group; with it the traced picture is sharp at every
  position. The maximum image height 0.211 is printed too (Ymax).
- The patent scales all lengths so that the focal length of the first position is 1.
- The largest image height is 0.211, the distance from the exit pupil to the image at the first
  position 0.989 (both printed).
- The table was read by an AI from the text of the patent and traced before it was taken.
