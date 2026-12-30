# Projection zoom lens, 14 elements, 1 to 2 mm

- lens: US9069157B2/example-7
- source: US9069157B2
- example: Example 7, in text.md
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
- Stop: 0.0928 behind surface 17, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 0.211.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.0282 | 0.0407 | 1.1234 | 0.1101 | -8.873e-05 |
| 2 | 1.414 | not given | not given | 0.5219 | 0.0534 | 0.5932 | 0.1339 | -6.54238e-05 |
| 3 | 2 | not given | not given | 1.1317 | 0.0705 | 0.0568 | 0.0434 | -7.74558e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3792 | 0.0484 | 1.8044 / 39.6 |  |
| 2 | 1.0203 | 0.1827 | 1.62299 / 58.2 |  |
| 3 | 6.165 | 0.0047 | air |  |
| 4 | 1.1435 | 0.1159 | 1.48749 / 70.2 |  |
| 5 | 2.118 | d5 | air |  |
| 6 | 1.4478 | 0.0391 | 1.7432 / 49.3 |  |
| 7 | 0.752 | 0.1433 | air |  |
| 8 | -1.4335 | 0.0562 | 1.51742 / 52.4 |  |
| 9 | 0.7584 | d9 | air |  |
| 10 | 0.9265 | 0.0796 | 1.8061 / 33.3 |  |
| 11 | 6.9536 | d11 | air |  |
| 12 | 1.1093 | 0.0526 | 1.7552 / 27.5 |  |
| 13 | 0.7075 | 0.0945 | 1.48749 / 70.2 |  |
| 14 | 25.9775 | 0.0047 | air |  |
| 15 | 1.0443 | 0.0793 | 1.48749 / 70.2 |  |
| 16 | -3.2331 | d16 | air |  |
| 17 | 0.4149 | 0.1661 | 1.6223 / 53.2 |  |
| 18 | -2.1966 | 0.0079 | air |  |
| 19 | -2.0308 | 0.0469 | 1.7432 / 49.3 |  |
| 20 | 0.2798 | 0.0065 | air |  |
| 21 | 0.277 | 0.0483 | 1.48749 / 70.2 |  |
| 22 | 0.3257 | 0.0778 | air |  |
| 23 | 0.6568 | 0.0379 | 1.76182 / 26.5 |  |
| 24 | 0.3982 | 0.0394 | air |  |
| 25 | 0.4535 | 0.0539 | 1.713 / 53.9 |  |
| 26 | 1.4398 | 0.6712 | air |  |
| 27 | infinity | 0.0469 | 1.50847 / 61.2 | plane plate |
| 28 | infinity | d28 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 7 |
| f_2 | focal length | position 2 | 1.414 | mm | 0.00566 | printed | Table 7 |
| f_3 | focal length | position 3 | 2 | mm | 0.008 | printed | Table 7 |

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
