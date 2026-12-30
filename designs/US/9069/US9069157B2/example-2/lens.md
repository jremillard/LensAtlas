# Projection zoom lens, 14 elements, 1 to 1.945 mm

- lens: US9069157B2/example-2
- source: US9069157B2
- example: Example 2, in text.md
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
- Stop: 0.031 behind surface 22, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 0.211.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.0592 | 0.0957 | 1.0965 | 0.0231 | -4.20131e-05 |
| 2 | 1.395 | not given | not given | 0.5466 | 0.0984 | 0.5739 | 0.0557 | -0.0001850028 |
| 3 | 1.945 | not given | not given | 1.1071 | 0.1218 | 0.0227 | 0.0229 | -1.09076e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2915 | 0.0484 | 1.8061 / 40.9 |  |
| 2 | 1.1852 | 0.1835 | 1.60311 / 60.6 |  |
| 3 | 10.5724 | 0.0047 | air |  |
| 4 | 1.2392 | 0.1306 | 1.48749 / 70.2 |  |
| 5 | 3.0077 | d5 | air |  |
| 6 | 16.0064 | 0.039 | 1.7433 / 49.2 |  |
| 7 | 1.0817 | 0.0661 | air |  |
| 8 | -12.6567 | 0.0562 | 1.56732 / 42.8 |  |
| 9 | 0.8777 | d9 | air |  |
| 10 | 1.1065 | 0.0856 | 1.7552 / 27.5 |  |
| 11 | 7.7222 | d11 | air |  |
| 12 | 1.077 | 0.0526 | 1.72825 / 28.5 |  |
| 13 | 0.8462 | 0.0947 | 1.48749 / 70.2 |  |
| 14 | -2.8719 | 0.0047 | air |  |
| 15 | 1.3856 | 0.0658 | 1.48749 / 70.2 |  |
| 16 | -5.0391 | d16 | air |  |
| 17 | 0.4421 | 0.0804 | 1.48749 / 70.2 |  |
| 18 | 1.0312 | 0.0261 | air |  |
| 19 | 3.4903 | 0.0546 | 1.713 / 53.9 |  |
| 20 | 0.9868 | 0.0283 | air |  |
| 21 | 0.5176 | 0.1185 | 1.69895 / 30.1 |  |
| 22 | 0.2992 | 0.0681 | air |  |
| 23 | 2.2783 | 0.039 | 1.80518 / 25.4 |  |
| 24 | 0.7238 | 0.1381 | air |  |
| 25 | 0.7811 | 0.0702 | 1.713 / 53.9 |  |
| 26 | -48.5974 | 0.6797 | air |  |
| 27 | infinity | 0.0468 | 1.50847 / 61.2 | plane plate |
| 28 | infinity | d28 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 |
| f_2 | focal length | position 2 | 1.395 | mm | 0.00558 | printed | Table 2 |
| f_3 | focal length | position 3 | 1.945 | mm | 0.00778 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed distance of the exit pupil from the image, 0.988 at the first
  position. It belongs to the last lens group; with it the traced picture is sharp at every
  position. The maximum image height 0.211 is printed too (Ymax).
- The patent scales all lengths so that the focal length of the first position is 1.
- The largest image height is 0.211, the distance from the exit pupil to the image at the first
  position 0.988 (both printed).
- The table was read by an AI from the text of the patent and traced before it was taken.
