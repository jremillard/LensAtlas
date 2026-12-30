# Projection zoom lens, 14 elements, 1 to 2 mm

- lens: US9069157B2/example-8
- source: US9069157B2
- example: Example 8, in text.md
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
- Stop: 0.042 behind surface 21, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 0.211.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.0313 | 0.0697 | 1.0325 | 0.0424 | 0.0001264064 |
| 2 | 1.414 | not given | not given | 0.4681 | 0.0755 | 0.5525 | 0.0798 | 0.0001688954 |
| 3 | 2 | not given | not given | 0.9827 | 0.0959 | 0.0585 | 0.0389 | 1.07847e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9136 | 0.0485 | 1.8044 / 39.6 |  |
| 2 | 1.063 | 0.191 | 1.62299 / 58.2 |  |
| 3 | 8.7926 | 0.0047 | air |  |
| 4 | 1.1189 | 0.1359 | 1.48749 / 70.2 |  |
| 5 | 2.5108 | d5 | air |  |
| 6 | 1.9667 | 0.0391 | 1.7432 / 49.3 |  |
| 7 | 0.8441 | 0.1113 | air |  |
| 8 | -1.6758 | 0.0563 | 1.56732 / 42.8 |  |
| 9 | 0.7875 | d9 | air |  |
| 10 | 1.0196 | 0.0833 | 1.7552 / 27.5 |  |
| 11 | 20.8192 | d11 | air |  |
| 12 | 1.0169 | 0.0527 | 1.72825 / 28.5 |  |
| 13 | 0.6999 | 0.1016 | 1.48749 / 70.2 |  |
| 14 | -7.1886 | 0.0047 | air |  |
| 15 | 1.2725 | 0.0765 | 1.48749 / 70.2 |  |
| 16 | -2.2211 | d16 | air |  |
| 17 | 0.4715 | 0.0807 | 1.48749 / 70.2 |  |
| 18 | 1.3951 | 0.0631 | air |  |
| 19 | 8.303 | 0.0469 | 1.72 / 50.2 |  |
| 20 | 0.4845 | 0.0383 | air |  |
| 21 | 0.3912 | 0.1215 | 1.7495 / 35.3 |  |
| 22 | 0.3292 | 0.0939 | air |  |
| 23 | 0.7339 | 0.0391 | 1.80518 / 25.4 |  |
| 24 | 0.409 | 0.0541 | air |  |
| 25 | 0.4905 | 0.0853 | 1.713 / 53.9 |  |
| 26 | 3.4295 | 0.6713 | air |  |
| 27 | infinity | 0.0469 | 1.50847 / 61.2 | plane plate |
| 28 | infinity | d28 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 8 |
| f_2 | focal length | position 2 | 1.414 | mm | 0.00566 | printed | Table 8 |
| f_3 | focal length | position 3 | 2 | mm | 0.008 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed distance of the exit pupil from the image, 0.991 at the first
  position. It belongs to the last lens group; with it the traced picture is sharp at every
  position. The maximum image height 0.211 is printed too (Ymax).
- The patent scales all lengths so that the focal length of the first position is 1.
- The largest image height is 0.211, the distance from the exit pupil to the image at the first
  position 0.991 (both printed).
- The table was read by an AI from the text of the patent and traced before it was taken.
