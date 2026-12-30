# Projection zoom lens, 19 elements, 53.2149 to 105.141 mm, f/2.045 to 2.8

- lens: US8891174B2/example-4
- source: US8891174B2
- example: Example 4, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53.2149 to 105.141
- f_number: 2.045 to 2.8
- half_field_deg: 13.8398 to 7.1075
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and projector using the same". It has 19
elements with spherical surfaces only. The focal length is 53.2149 to 105.141 mm at f/2.045 to 2.8,
with a half field of 13.8398 to 7.1075 degrees. The table gives 3 positions.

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
| 1 | 53.2149 | 2.04502 | 13.83975 | 9.74 | 30.4 | 3.17 | 13.81 | 2.16 | 5390 |
| 2 | 74.0379 | 2.5 | 10.04135 | 23.23 | 14.85 | 2.98 | 5.4 | 11.03 | 8460 |
| 3 | 105.141 | 2.8 | 7.10745 | 37.57 | 0.05 | 0.93 | 0.63 | 17.72 | 10500 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.183 | 14.04 | 1.487 / 70.2 |  |
| 2 | -114.691 | 4.23 | 1.723 / 37.9 |  |
| 3 | -308.109 | 4.56 | air |  |
| 4 | 59.709 | 6.99 | 1.487 / 70.2 |  |
| 5 | 55.751 | d5 | air |  |
| 6 | 44.277 | 1.48 | 1.487 / 70.2 |  |
| 7 | 22.321 | 3.77 | air |  |
| 8 | 45.199 | 1.32 | 1.487 / 70.2 |  |
| 9 | 31.665 | 5.36 | air |  |
| 10 | -80.699 | 1.53 | 1.487 / 70.2 |  |
| 11 | 25.482 | 4.99 | 1.785 / 44.2 |  |
| 12 | 158.25 | 1.52 | air |  |
| 13 | -97.934 | 1.34 | 1.772 / 49.6 |  |
| 14 | -185.53 | d14 | air |  |
| 15 | infinity | 4.91 | air | stop |
| 16 | -25.572 | 1.63 | 1.698 / 30.1 |  |
| 17 | 86.629 | 6.85 | 1.729 / 54.6 |  |
| 18 | -43.241 | d18 | air |  |
| 19 | -127.233 | 3.94 | 1.808 / 22.7 |  |
| 20 | -47.086 | d20 | air |  |
| 21 | 36.381 | 6.98 | 1.808 / 22.7 |  |
| 22 | 114.965 | 1.52 | air |  |
| 23 | 11107.85 | 8.66 | 1.729 / 54.6 |  |
| 24 | -112.994 | 2.47 | air |  |
| 25 | -240.893 | 2.68 | 1.805 / 25.4 |  |
| 26 | 21.369 | 8.26 | 1.603 / 60.6 |  |
| 27 | -80.911 | 1.56 | air |  |
| 28 | -38.06 | 1.92 | 1.806 / 33.2 |  |
| 29 | 39.704 | 6.69 | 1.487 / 70.2 |  |
| 30 | -56.393 | 0.95 | air |  |
| 31 | -160.674 | 2.23 | 1.497 / 81.5 |  |
| 32 | -92.096 | d32 | air |  |
| 33 | 86.775 | 4.23 | 1.805 / 25.4 |  |
| 34 | -207.912 | 2.83 | air |  |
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

- The patent prints the focal lengths 53.2149, 74.0379 and 105.141. The focal lengths calculated
  from the table are about 2 mm longer at every position. At the printed screen distances the
  picture is sharp and lies at the printed place, so the table is taken as right.
- The table is for a screen a few meters away. The printed focal lengths probably belong to the setting
  for a far screen, as in example 1 (see US8958161B2/example-1).
- The table was read by an AI from the text of the patent and traced before it was taken.
