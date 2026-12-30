# Projection lens, 13 elements, focal length 1

- lens: US7880973B2/example-3
- source: US7880973B2
- example: Table 3 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 13 elements with spherical surfaces only. The focal length is 1, with a half field of 31.9
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- F-number: not given in the text. No expected value depends on it. Use F/1.9 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | half field (deg) | d8 | d10 | d26 |
|---|---|---|---|---|---|---|
| 1 | 1 | 69.35 | 31.9 | 1.049 | 0.297 | 0.001757974 |
| 2 | 1 | 99.02 | 31.9 | 1.045 | 0.302 | 0.00074132 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.815 | 0.561 | 1.7292 / 54.7 | element 1 |
| 2 | 8.263 | 0.01 | air |  |
| 3 | 2.249 | 0.148 | 1.7725 / 49.6 | element 2 |
| 4 | 1.37 | 0.378 | air |  |
| 5 | 3.838 | 0.126 | 1.8061 / 40.9 | element 3 |
| 6 | 1.386 | 0.519 | air |  |
| 7 | -2.598 | 0.096 | 1.8467 / 23.8 | element 4 |
| 8 | 3.262 | d8 | air |  |
| 9 | -270.676 | 0.364 | 1.6968 / 55.5 | element 5 |
| 10 | -2.378 | d10 | air |  |
| 11 | 3.144 | 0.105 | 1.8052 / 25.4 | element 6 |
| 12 | 1.401 | 0.444 | 1.7847 / 25.7 | element 7 |
| 13 | infinity | 0.842 | air |  |
| 14 | infinity | 0.955 | air | stop |
| 15 | 116.062 | 0.096 | 1.7725 / 49.6 | element 8 |
| 16 | 1.91 | 0.08 | air |  |
| 17 | 41.372 | 0.432 | 1.5814 / 40.7 | element 9 |
| 18 | -0.781 | 0.207 | 1.8467 / 23.8 | element 10 |
| 19 | -2.108 | 0.26 | air |  |
| 20 | 32.236 | 0.399 | 1.497 / 81.5 | element 11 |
| 21 | -1.664 | 0.01 | air |  |
| 22 | 3.28 | 0.526 | 1.603 / 65.4 | element 12 |
| 23 | -2.054 | 0.092 | 1.7552 / 27.5 | element 13 |
| 24 | -4.061 | 0.52 | air |  |
| 25 | infinity | 1.881 | 1.5163 / 64 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The table gives magnifications of 72.0 and 101.7 times instead of object distances. The object
  distances are calculated from them.
- The text gives F-numbers of 1.90 or 1.93 without saying which example has which, and a full field
  of 63.8 degrees for all three.
- The patent calls surface 14 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
