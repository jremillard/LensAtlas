# Projection zoom lens, 19 elements, 54.1236 to 106.09 mm, f/2.045 to 2.8

- lens: US8891174B2/example-6
- source: US8891174B2
- example: Example 6, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 54.1236 to 106.09
- f_number: 2.045 to 2.8
- half_field_deg: 13.6161 to 7.0446
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and projector using the same". It has 19
elements with spherical surfaces only. The focal length is 54.1236 to 106.09 mm at f/2.045 to 2.8,
with a half field of 13.6161 to 7.0446 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d32 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 54.1236 | 2.04502 | 13.61615 | 3.07 | 20.43 | 21.9 | 1.14 | 5390 |
| 2 | 60.0793 | 2.5 | 12.3096 | 5.56 | 18.54 | 15.76 | 6.15 | 8460 |
| 3 | 106.09 | 2.8 | 7.04455 | 19.08 | 5.62 | 3.52 | 17.6 | 10500 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.594 | 13.54 | 1.487 / 70.2 |  |
| 2 | -85.594 | 3.34 | 1.723 / 37.9 |  |
| 3 | -172.821 | 3.02 | air |  |
| 4 | 42.298 | 5.33 | 1.487 / 70.2 |  |
| 5 | 66.644 | d5 | air |  |
| 6 | 44.977 | 1.73 | 1.487 / 70.2 |  |
| 7 | 19.277 | 4.27 | air |  |
| 8 | 38.275 | 2.11 | 1.487 / 70.2 |  |
| 9 | 32.641 | 8.74 | air |  |
| 10 | -92.509 | 1.65 | 1.487 / 70.2 |  |
| 11 | 21.145 | 4.84 | 1.785 / 44.2 |  |
| 12 | 64.071 | 3.55 | air |  |
| 13 | -53.73 | 5.02 | 1.772 / 49.6 |  |
| 14 | 624.016 | d14 | air |  |
| 15 | infinity | 1.14 | air | stop |
| 16 | -178.597 | 1.84 | 1.698 / 30.1 |  |
| 17 | 103.393 | 5.39 | 1.729 / 54.6 |  |
| 18 | -65.027 | 0.67 | air |  |
| 19 | 197.887 | 3.19 | 1.808 / 22.7 |  |
| 20 | -326.338 | d20 | air |  |
| 21 | 37.154 | 4.76 | 1.808 / 22.7 |  |
| 22 | 45.299 | 2.84 | air |  |
| 23 | 126.978 | 8.03 | 1.729 / 54.6 |  |
| 24 | -189.398 | 1.48 | air |  |
| 25 | 491.1 | 3.76 | 1.805 / 25.4 |  |
| 26 | 32.703 | 5.15 | 1.603 / 60.6 |  |
| 27 | -519.55 | 2.31 | air |  |
| 28 | -45.293 | 3.55 | 1.806 / 33.2 |  |
| 29 | 45.293 | 6.16 | 1.487 / 70.2 |  |
| 30 | -73.442 | 1.69 | air |  |
| 31 | -114.289 | 3.63 | 1.497 / 81.5 |  |
| 32 | -44.423 | d32 | air |  |
| 33 | 74.76 | 5.89 | 1.805 / 25.4 |  |
| 34 | -418.278 | 5.78 | air |  |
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

- The patent prints the focal lengths 54.1236, 60.0793 and 106.09. The focal lengths calculated from
  the table are about 2 mm longer at every position. At the printed screen distances the picture is
  sharp and lies at the printed place, so the table is taken as right.
- The table is for a screen a few meters away. The printed focal lengths probably belong to the setting
  for a far screen, as in example 1 (see US8958161B2/example-1).
- The table was read by an AI from the text of the patent and traced before it was taken.
