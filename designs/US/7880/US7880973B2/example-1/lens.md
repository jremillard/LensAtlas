# Projection lens, 14 elements, focal length 1

- lens: US7880973B2/example-1
- source: US7880973B2
- example: Table 1 in text.md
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

| position | focal length | object distance | half field (deg) | d8 | d10 | d27 |
|---|---|---|---|---|---|---|
| 1 | 1 | 69.37 | 31.9 | 1.083 | 0.633 | -0.001364774 |
| 2 | 1 | 99.08 | 31.9 | 1.078 | 0.638 | -0.001606766 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.869 | 0.563 | 1.7725 / 49.6 | element 1 |
| 2 | 7.542 | 0.032 | air |  |
| 3 | 2.241 | 0.146 | 1.7725 / 49.6 | element 2 |
| 4 | 1.345 | 0.379 | air |  |
| 5 | 3.788 | 0.109 | 1.713 / 53.9 | element 3 |
| 6 | 1.314 | 0.527 | air |  |
| 7 | -2.624 | 0.092 | 1.8467 / 23.8 | element 4 |
| 8 | 3.426 | d8 | air |  |
| 9 | -46.96 | 0.348 | 1.7725 / 49.6 | element 5 |
| 10 | -2.476 | d10 | air |  |
| 11 | 3.292 | 0.084 | 1.8052 / 25.4 | element 6 |
| 12 | 1.332 | 0.392 | 1.74 / 28.3 | element 7 |
| 13 | infinity | 0.644 | air |  |
| 14 | infinity | 0.9 | air | stop |
| 15 | infinity | 0.264 | 1.699 / 30.1 | element 8 |
| 16 | -0.966 | 0.085 | 1.5638 / 60.7 | element 9 |
| 17 | 1.882 | 0.079 | air |  |
| 18 | 40.714 | 0.37 | 1.5163 / 64.1 | element 10 |
| 19 | -0.777 | 0.084 | 1.8467 / 23.8 | element 11 |
| 20 | -2.149 | 0.58 | air |  |
| 21 | -71.865 | 0.352 | 1.497 / 81.5 | element 12 |
| 22 | -1.677 | 0.01 | air |  |
| 23 | 3.327 | 0.502 | 1.603 / 65.4 | element 13 |
| 24 | -1.81 | 0.092 | 1.7847 / 26.3 | element 14 |
| 25 | -4.422 | 0.524 | air |  |
| 26 | infinity | 1.882 | 1.5163 / 64 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table 1 in text.md |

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
