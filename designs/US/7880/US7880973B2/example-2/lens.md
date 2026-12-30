# Projection lens, 14 elements, focal length 1

- lens: US7880973B2/example-2
- source: US7880973B2
- example: Table 2 in text.md
- type: projection lens
- elements: 14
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
has 14 elements with spherical surfaces only. The focal length is 1, with a half field of 31.9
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

| position | focal length | object distance | half field (deg) | d8 | d10 | d28 |
|---|---|---|---|---|---|---|
| 1 | 1 | 69.4 | 31.9 | 1.001 | 0.718 | 0.0004953302 |
| 2 | 1 | 99.09 | 31.9 | 0.996 | 0.723 | 0.000301294 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.861 | 0.523 | 1.804 / 46.6 | element 1 |
| 2 | 7.13 | 0.01 | air |  |
| 3 | 2.218 | 0.147 | 1.804 / 46.6 | element 2 |
| 4 | 1.368 | 0.389 | air |  |
| 5 | 3.624 | 0.109 | 1.7725 / 49.6 | element 3 |
| 6 | 1.316 | 0.555 | air |  |
| 7 | -2.694 | 0.092 | 1.8467 / 23.8 | element 4 |
| 8 | 3.449 | d8 | air |  |
| 9 | -33.619 | 0.351 | 1.7725 / 49.6 | element 5 |
| 10 | -2.433 | d10 | air |  |
| 11 | 3.204 | 0.084 | 1.8052 / 25.4 | element 6 |
| 12 | 1.342 | 0.419 | 1.7552 / 27.5 | element 7 |
| 13 | infinity | 0.66 | air |  |
| 14 | infinity | 0.858 | air | stop |
| 15 | 137.802 | 0.164 | 1.8467 / 23.8 | element 8 |
| 16 | -2.371 | 0.121 | air |  |
| 17 | -2.447 | 0.084 | 1.7495 / 35.3 | element 9 |
| 18 | 1.853 | 0.104 | air |  |
| 19 | 36.608 | 0.368 | 1.5814 / 40.7 | element 10 |
| 20 | -0.788 | 0.084 | 1.8467 / 23.8 | element 11 |
| 21 | -2.122 | 0.532 | air |  |
| 22 | 136.654 | 0.381 | 1.497 / 81.5 | element 12 |
| 23 | -1.667 | 0.01 | air |  |
| 24 | 3.405 | 0.512 | 1.603 / 65.4 | element 13 |
| 25 | -1.982 | 0.095 | 1.7847 / 26.3 | element 14 |
| 26 | -4.027 | 0.55 | air |  |
| 27 | infinity | 1.881 | 1.5163 / 64 | glass block or cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table 2 in text.md |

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
