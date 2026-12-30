# Projection zoom lens, 19 elements, 53.7698 to 105.816 mm, f/2.045 to 2.8

- lens: US8891174B2/example-3
- source: US8891174B2
- example: Example 3, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53.7698 to 105.816
- f_number: 2.045 to 2.8
- half_field_deg: 13.7023 to 7.0626
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom lens and projector using the same". It has 19
elements with spherical surfaces only. The focal length is 53.7698 to 105.816 mm at f/2.045 to 2.8,
with a half field of 13.7023 to 7.0626 degrees. The table gives 3 positions.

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
| 1 | 53.7698 | 2.04502 | 13.70235 | 10.84 | 28.39 | 1.89 | 12.5 | 2.2 | 5390 |
| 2 | 78.4359 | 2.5 | 9.48885 | 20.19 | 12.8 | 2.16 | 5.21 | 14.57 | 8460 |
| 3 | 105.816 | 2.8 | 7.06265 | 27.08 | 1.7 | 1.04 | 0.9 | 23.9 | 10500 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.357 | 10.72 | 1.487 / 70.2 |  |
| 2 | -104.562 | 3.23 | 1.723 / 37.9 |  |
| 3 | -184.573 | 0.29 | air |  |
| 4 | 56.801 | 4 | 1.487 / 70.2 |  |
| 5 | 84.267 | d5 | air |  |
| 6 | 40.497 | 3.34 | 1.487 / 70.2 |  |
| 7 | 23.564 | 3.78 | air |  |
| 8 | 54.033 | 3.07 | 1.487 / 70.2 |  |
| 9 | 32.059 | 5.94 | air |  |
| 10 | -115.83 | 1.54 | 1.487 / 70.2 |  |
| 11 | 26.056 | 4.68 | 1.785 / 44.2 |  |
| 12 | 143.683 | 1.92 | air |  |
| 13 | -60.194 | 1.39 | 1.772 / 49.6 |  |
| 14 | -913.783 | d14 | air |  |
| 15 | infinity | 4.95 | air | stop |
| 16 | -25.625 | 1.67 | 1.698 / 30.1 |  |
| 17 | 174.295 | 6.03 | 1.729 / 54.6 |  |
| 18 | -42.408 | d18 | air |  |
| 19 | -133.041 | 4.11 | 1.808 / 22.7 |  |
| 20 | -45.261 | d20 | air |  |
| 21 | 36.945 | 6.26 | 1.808 / 22.7 |  |
| 22 | 114.965 | 1.54 | air |  |
| 23 | -3067.535 | 8.34 | 1.729 / 54.6 |  |
| 24 | -111.85 | 2.55 | air |  |
| 25 | -216.994 | 2.37 | 1.805 / 25.4 |  |
| 26 | 22.188 | 8.1 | 1.603 / 60.6 |  |
| 27 | -88.734 | 1.37 | air |  |
| 28 | -41.221 | 1.94 | 1.806 / 33.2 |  |
| 29 | 42.108 | 6.53 | 1.487 / 70.2 |  |
| 30 | -62.148 | 7.74 | air |  |
| 31 | 2998.418 | 3.47 | 1.497 / 81.5 |  |
| 32 | -107.524 | d32 | air |  |
| 33 | 79.808 | 5.3 | 1.805 / 25.4 |  |
| 34 | -414.794 | 4.5 | air |  |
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

- The patent prints the focal lengths 53.7698, 78.4359 and 105.816. The focal lengths calculated
  from the table are about 2 mm longer at every position. At the printed screen distances the
  picture is sharp and lies at the printed place, so the table is taken as right.
- The table is for a screen a few meters away. The printed focal lengths probably belong to the setting
  for a far screen, as in example 1 (see US8958161B2/example-1).
- The table was read by an AI from the text of the patent and traced before it was taken.
