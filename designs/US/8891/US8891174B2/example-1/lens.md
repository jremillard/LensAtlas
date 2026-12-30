# Projection zoom lens, 16 elements, 53.5995 to 105.6409 mm, f/2.28 to 3.1

- lens: US8891174B2/example-1
- source: US8891174B2
- example: Example 1, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53.5995 to 105.6409
- f_number: 2.28 to 3.1
- half_field_deg: 13.7442 to 7.0742
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and projector using the same". It has 16
elements with spherical surfaces only. The focal length is 53.5995 to 105.6409 mm at f/2.28 to 3.1,
with a half field of 13.7442 to 7.0742 degrees. The table gives 3 positions.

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
| 1 | 53.5995 | 2.28 | 13.74425 | 23.38 | 28.13 | 2.77 | 17.63 | 8.83 | 5390 |
| 2 | 75.2824 | 2.8 | 9.87865 | 35.23 | 15.01 | 2.83 | 8.78 | 17.77 | 8460 |
| 3 | 105.6409 | 3.1 | 7.0742 | 45.63 | 3.65 | 1.26 | 1.59 | 27.13 | 10500 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.308 | 9.85 | 1.487 / 70.2 |  |
| 2 | -106.082 | 3.16 | 1.72 / 46.0 |  |
| 3 | -188.372 | 0.22 | air |  |
| 4 | 65.115 | 4.05 | 1.516 / 64.1 |  |
| 5 | 90.459 | d5 | air |  |
| 6 | 238.217 | 1.65 | 1.603 / 60.6 |  |
| 7 | 26.675 | 7.52 | air |  |
| 8 | -60.008 | 1.4 | 1.516 / 64.1 |  |
| 9 | 30.708 | 3.4 | 1.799 / 42.2 |  |
| 10 | 207.738 | d10 | air |  |
| 11 | infinity | 3.83 | air | stop |
| 12 | -25.981 | 1.83 | 1.698 / 30.1 |  |
| 13 | 56.193 | 7.1 | 1.696 / 55.5 |  |
| 14 | -46.339 | d14 | air |  |
| 15 | -479.991 | 4.05 | 1.808 / 22.7 |  |
| 16 | -53.463 | d16 | air |  |
| 17 | 33.545 | 4.75 | 1.808 / 22.7 |  |
| 18 | 63.732 | 4.19 | air |  |
| 19 | -119.184 | 2.53 | 1.516 / 64.1 |  |
| 20 | -82.12 | 3.54 | air |  |
| 21 | 92.619 | 1.72 | 1.805 / 25.4 |  |
| 22 | 20.404 | 13.75 | 1.603 / 60.6 |  |
| 23 | -116.593 | 2.03 | air |  |
| 24 | -38.474 | 1.95 | 1.806 / 33.3 |  |
| 25 | 38.482 | 7.35 | 1.516 / 64.1 |  |
| 26 | -56.368 | d26 | air |  |
| 27 | 88.275 | 5.05 | 1.805 / 25.4 |  |
| 28 | -167.93 | 3.94 | air |  |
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

- The patent prints the focal lengths 53.5995, 75.2824 and 105.6409. The focal lengths calculated
  from the table are about 2 mm longer at every position. At the printed screen distances the
  picture is sharp and lies at the printed place, so the table is taken as right.
- The table is for a screen a few meters away. US8958161B2/example-1 is the same lens set for a far screen (space 5 is
  20.35 instead of 23.38 at the first position), and there the printed focal lengths come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
