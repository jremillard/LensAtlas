# Projection zoom lens, 19 elements, 53.7358 to 105.738 mm, f/2.045 to 2.8

- lens: US8891174B2/example-5
- source: US8891174B2
- example: Example 5, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53.7358 to 105.738
- f_number: 2.045 to 2.8
- half_field_deg: 13.7107 to 7.0678
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and projector using the same". It has 19
elements with spherical surfaces only. The focal length is 53.7358 to 105.738 mm at f/2.045 to 2.8,
with a half field of 13.7107 to 7.0678 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 | d20 | d32 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 53.7358 | 2.04502 | 13.7107 | 8.53 | 30.29 | 3.26 | 9.31 | 3.19 | 5390 |
| 2 | 81.2292 | 2.5 | 9.1682 | 19.66 | 11.03 | 2.47 | 4.31 | 16.16 | 8460 |
| 3 | 105.738 | 2.8 | 7.0678 | 25.75 | 0.6 | 0.33 | 0.68 | 25.95 | 10500 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 203.054 | 7.16 | 1.487 / 70.2 |  |
| 2 | -110.11 | 3.24 | 1.723 / 37.9 |  |
| 3 | -162.644 | 0.23 | air |  |
| 4 | 53.13 | 4.28 | 1.487 / 70.2 |  |
| 5 | 89.152 | d5 | air |  |
| 6 | 39.195 | 2.96 | 1.487 / 70.2 |  |
| 7 | 24.024 | 4.18 | air |  |
| 8 | 56.203 | 3.86 | 1.487 / 70.2 |  |
| 9 | 31.839 | 5.4 | air |  |
| 10 | -115.883 | 1.54 | 1.487 / 70.2 |  |
| 11 | 26.032 | 4.88 | 1.785 / 44.2 |  |
| 12 | 163.493 | 1.94 | air |  |
| 13 | -64.582 | 1.38 | 1.772 / 49.6 |  |
| 14 | -395.315 | d14 | air |  |
| 15 | infinity | 4.9 | air | stop |
| 16 | -26.308 | 1.62 | 1.698 / 30.1 |  |
| 17 | 135.086 | 6.6 | 1.729 / 54.6 |  |
| 18 | -42.063 | d18 | air |  |
| 19 | -128.365 | 4.03 | 1.808 / 22.7 |  |
| 20 | -46.56 | d20 | air |  |
| 21 | 37.117 | 6.33 | 1.808 / 22.7 |  |
| 22 | 114.965 | 1.6 | air |  |
| 23 | 21298.686 | 9.38 | 1.729 / 54.6 |  |
| 24 | -109.96 | 1.82 | air |  |
| 25 | -220.324 | 3.22 | 1.805 / 25.4 |  |
| 26 | 22.02 | 7.74 | 1.603 / 60.6 |  |
| 27 | -91.209 | 1.38 | air |  |
| 28 | -41.557 | 2.84 | 1.806 / 33.2 |  |
| 29 | 40.892 | 9.6 | 1.487 / 70.2 |  |
| 30 | -68.37 | 8.76 | air |  |
| 31 | -806.429 | 3.91 | 1.497 / 81.5 |  |
| 32 | -107.099 | d32 | air |  |
| 33 | 79.671 | 5.6 | 1.805 / 25.4 |  |
| 34 | -417.506 | 1.62 | air |  |
| 35 | infinity | 1.5 | air |  |
| 36 | infinity | 28 | 1.516 / 64.1 | plane plate |
| 37 | infinity | 7.82 | 1.516 / 64.1 | plane plate |
| 38 | infinity | 2.04 | air |  |
| 39 | infinity | 19.5 | 1.805 / 25.4 | plane plate |
| 40 | infinity | 3.1 | air |  |
| 41 | infinity | 1.32 | 1.516 / 64.1 | plane plate |
| 42 | infinity | 2.08 | air |  |
| 43 | infinity | 0.7 | 1.516 / 64.1 | plane plate |
| 44 | infinity | 1.24 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the paraxial image behind the last surface | position 1, screen at the printed distance | 1.24 | mm | 0.2 | printed | last distance of the table |
| image_2 | distance of the paraxial image behind the last surface | position 2, screen at the printed distance | 1.24 | mm | 0.2 | printed | last distance of the table |
| image_3 | distance of the paraxial image behind the last surface | position 3, screen at the printed distance | 1.24 | mm | 0.2 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal lengths 53.7358, 81.2292 and 105.738. The focal lengths calculated
  from the table are about 2 mm longer at every position. At the printed screen distances the
  picture is sharp and lies at the printed place, so the table is taken as right.
- The table is for a screen a few meters away. The printed focal lengths probably belong to the setting
  for a far screen, as in example 1 (see US8958161B2/example-1).
- The table was read by an AI from the text of the patent and traced before it was taken.
