# Projection zoom lens, 14 elements, 1 to 1.945 mm

- lens: US9069157B2/example-3
- source: US9069157B2
- example: Example 3, in text.md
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
- Stop: 0.0855 behind surface 21, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 0.209.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.1125 | 0.1318 | 0.8351 | 0.1063 | -0.0002338679 |
| 2 | 1.395 | not given | not given | 0.4509 | 0.1296 | 0.4529 | 0.1522 | -0.000130253 |
| 3 | 1.945 | not given | not given | 0.8811 | 0.1577 | 0.0444 | 0.1024 | -5.04153e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1105 | 0.048 | 1.8061 / 40.9 |  |
| 2 | 1.031 | 0.192 | 1.48749 / 70.2 |  |
| 3 | 5.3884 | 0.0047 | air |  |
| 4 | 1.0437 | 0.1707 | 1.48749 / 70.2 |  |
| 5 | 3.9438 | d5 | air |  |
| 6 | 3.3063 | 0.0387 | 1.713 / 53.9 |  |
| 7 | 0.8851 | 0.0896 | air |  |
| 8 | -1.7294 | 0.0387 | 1.56732 / 42.8 |  |
| 9 | 0.8397 | d9 | air |  |
| 10 | 1.2683 | 0.0747 | 1.80518 / 25.4 |  |
| 11 | 11.6863 | d11 | air |  |
| 12 | 1.1066 | 0.0372 | 1.69895 / 30.1 |  |
| 13 | 0.7308 | 0.1374 | 1.48749 / 70.2 |  |
| 14 | -1.1791 | 0.0047 | air |  |
| 15 | 1.2652 | 0.0572 | 1.48749 / 70.2 |  |
| 16 | 9.4136 | d16 | air |  |
| 17 | -1.3734 | 0.0387 | 1.7432 / 49.3 |  |
| 18 | -5.1033 | 0.0142 | air |  |
| 19 | 0.5858 | 0.0697 | 1.713 / 53.9 |  |
| 20 | 1.1146 | 0.1195 | air |  |
| 21 | 0.6654 | 0.1178 | 1.69895 / 30.1 |  |
| 22 | 0.3994 | 0.0865 | air |  |
| 23 | 1.8913 | 0.0387 | 1.64769 / 33.8 |  |
| 24 | 0.3963 | 0.0647 | air |  |
| 25 | 0.5123 | 0.0697 | 1.60311 / 60.6 |  |
| 26 | -4.2626 | 0.6789 | air |  |
| 27 | infinity | 0.0465 | 1.50847 / 61.2 | plane plate |
| 28 | infinity | d28 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_2 | focal length | position 2 | 1.395 | mm | 0.00558 | printed | Table 3 |
| f_3 | focal length | position 3 | 1.945 | mm | 0.00778 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed distance of the exit pupil from the image, 0.981 at the first
  position. It belongs to the last lens group; with it the traced picture is sharp at every
  position. The maximum image height 0.209 is printed too (Ymax).
- The patent scales all lengths so that the focal length of the first position is 1.
- The largest image height is 0.209, the distance from the exit pupil to the image at the first
  position 0.981 (both printed).
- The table was read by an AI from the text of the patent and traced before it was taken.
