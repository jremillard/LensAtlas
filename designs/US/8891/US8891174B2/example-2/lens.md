# Projection zoom lens, 16 elements, 53.6041 to 105.668 mm, f/2.33 to 3.1

- lens: US8891174B2/example-2
- source: US8891174B2
- example: Example 2, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53.6041 to 105.668
- f_number: 2.33 to 3.1
- half_field_deg: 13.7431 to 7.0724
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and projector using the same". It has 16
elements with spherical surfaces only. The focal length is 53.6041 to 105.668 mm at f/2.33 to 3.1,
with a half field of 13.7431 to 7.0724 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d16 | d26 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 53.6041 | 2.33 | 13.7431 | 24.81 | 22.82 | 1.24 | 25.84 | 1.89 | 5390 |
| 2 | 76.2651 | 2.8 | 9.75385 | 35.93 | 11.24 | 1.91 | 11.77 | 14.6 | 8460 |
| 3 | 105.668 | 3.1 | 7.0724 | 46.06 | 3.08 | 0.72 | 1.03 | 24.18 | 10500 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.355 | 10.87 | 1.487 / 70.2 |  |
| 2 | -85.487 | 2.39 | 1.717 / 47.9 |  |
| 3 | -146.952 | 0.27 | air |  |
| 4 | 66.896 | 3.94 | 1.516 / 64.1 |  |
| 5 | 90.039 | d5 | air |  |
| 6 | 239.836 | 2.38 | 1.603 / 60.6 |  |
| 7 | 35.833 | 5.69 | air |  |
| 8 | -61.996 | 1.56 | 1.516 / 64.1 |  |
| 9 | 39.49 | 2.84 | 1.786 / 44.2 |  |
| 10 | 87.643 | d10 | air |  |
| 11 | infinity | 5.84 | air | stop |
| 12 | -24.461 | 2.52 | 1.699 / 30.1 |  |
| 13 | 67.213 | 6.31 | 1.713 / 53.9 |  |
| 14 | -43.675 | d14 | air |  |
| 15 | -261.846 | 3.87 | 1.808 / 22.8 |  |
| 16 | -50.145 | d16 | air |  |
| 17 | 33.034 | 5.96 | 1.808 / 22.8 |  |
| 18 | 86.92 | 3.48 | air |  |
| 19 | -140.997 | 6.22 | 1.516 / 64.1 |  |
| 20 | -82.169 | 1.08 | air |  |
| 21 | 144.726 | 1.74 | 1.805 / 25.4 |  |
| 22 | 19.564 | 10.83 | 1.603 / 60.6 |  |
| 23 | -91.989 | 2.33 | air |  |
| 24 | -36.171 | 3.36 | 1.806 / 33.3 |  |
| 25 | 35.264 | 7.14 | 1.516 / 64.1 |  |
| 26 | -55.492 | d26 | air |  |
| 27 | 74.88 | 5.3 | 1.805 / 25.4 |  |
| 28 | -223.659 | 4.41 | air |  |
| 29 | infinity | 1.5 | air |  |
| 30 | infinity | 28 | 1.516 / 64.1 | plane plate |
| 31 | infinity | 7.82 | 1.516 / 64.1 | plane plate |
| 32 | infinity | 2.04 | air |  |
| 33 | infinity | 19.5 | 1.805 / 25.4 | plane plate |
| 34 | infinity | 3.1 | air |  |
| 35 | infinity | 1.32 | 1.516 / 64.1 | plane plate |
| 36 | infinity | 2.08 | air |  |
| 37 | infinity | 0.7 | 1.516 / 64.1 | plane plate |
| 38 | infinity | 1.24 | air |  |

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

- The patent prints the focal lengths 53.6041, 76.2651 and 105.668. The focal lengths calculated
  from the table are about 2 mm longer at every position. At the printed screen distances the
  picture is sharp and lies at the printed place, so the table is taken as right.
- The table is for a screen a few meters away. The printed focal lengths probably belong to the setting
  for a far screen, as in example 1 (see US8958161B2/example-1).
- The table was read by an AI from the text of the patent and traced before it was taken.
