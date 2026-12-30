# Projection zoom lens, 16 elements, 86.563 to 143.771 mm, f/2.498 to 2.512

- lens: US12007539B2/example-3
- source: US12007539B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 86.563 to 143.771
- f_number: 2.498 to 2.512
- half_field_deg: 11.474 to 6.899
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Panasonic from the patent "Projection lens system and image projection
device". It has 16 elements with spherical surfaces only. The focal length is 86.563 to 143.771 mm
at f/2.498 to 2.512, with a half field of 11.474 to 6.899 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d33 |
|---|---|---|---|---|---|---|
| 1 | 86.563 | 2.498 | 11.474 | 2 | 43.888 | 20.426 |
| 2 | 121.329 | 2.509 | 8.178 | 24.86 | 15.395 | 26.06 |
| 3 | 143.771 | 2.512 | 6.899 | 36.609 | 2.549 | 27.157 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 276.904 | 2.9 | 1.5927 / 35.3 |  |
| 2 | 100.265 | 4.039 | air |  |
| 3 | 220.471 | 4.496 | 1.497 / 81.6 |  |
| 4 | 1896.404 | 0.2 | air |  |
| 5 | 90.627 | 9.778 | 1.497 / 81.6 |  |
| 6 | -688.185 | d6 | air |  |
| 7 | 95.825 | 6.4 | 1.5927 / 35.3 |  |
| 8 | 1719.42 | 14.879 | air |  |
| 9 | 994.923 | 2 | 1.48749 / 70.4 |  |
| 10 | 56.692 | 4.753 | air |  |
| 11 | -117.05 | 2 | 1.48749 / 70.4 |  |
| 12 | 54.436 | 5.268 | air |  |
| 13 | -81.01 | 2 | 1.48749 / 70.4 |  |
| 14 | 408.826 | 4.449 | air |  |
| 15 | 107.458 | 6.741 | 1.618 / 63.4 |  |
| 16 | 4116.797 | d16 | air |  |
| 17 | infinity | 13.647 | air | stop |
| 18 | 184.893 | 11 | 1.59282 / 68.6 |  |
| 19 | -162.609 | 2.087 | air |  |
| 20 | -83.078 | 2.2 | 1.673 / 38.3 |  |
| 21 | -139.302 | 29.616 | air |  |
| 22 | 56.238 | 11.133 | 1.497 / 81.6 |  |
| 23 | -193.121 | 11.203 | air |  |
| 24 | -277.929 | 2.2 | 1.7433 / 49.2 |  |
| 25 | 64.25 | 3.068 | air |  |
| 26 | 128.551 | 7.638 | 1.59282 / 68.6 |  |
| 27 | -101.362 | 13.213 | air |  |
| 28 | -44.273 | 2.2 | 1.51823 / 58.9 |  |
| 29 | 73.02 | 1.996 | air |  |
| 30 | 85.36 | 13.792 | 1.497 / 81.6 |  |
| 31 | -66.051 | 0.2 | air |  |
| 32 | 90.527 | 9.276 | 1.59282 / 68.6 |  |
| 33 | -897.559 | d33 | air |  |
| 34 | infinity | 95 | 1.5168 / 64.2 | plane plate |
| 35 | infinity | 3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 86.563 | mm | 0.346 | printed | Table 7 |
| f_2 | focal length | position 2 | 121.329 | mm | 0.485 | printed | Table 7 |
| f_3 | focal length | position 3 | 143.771 | mm | 0.575 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table ends with the glass block and prints no distance behind it. At all three zoom positions
  of all three examples the light comes to a focus 3.00 mm behind the block (2.995 to 3.005 mm), so
  3 mm is used here. The table prints no other number for it.
- The table was read by an AI from the text of the patent and traced before it was taken.
