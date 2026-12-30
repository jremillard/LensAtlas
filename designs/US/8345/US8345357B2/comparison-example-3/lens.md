# Projection lens, 15 elements, 42.4 mm, f/2.5

- lens: US8345357B2/comparison-example-3
- source: US8345357B2
- example: Comparison example 3, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 42.4
- f_number: 2.5
- half_field_deg: 17.4156
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Optical system, image projection apparatus including the
same and an image pickup device". It has 15 elements with spherical surfaces only. The focal length
is 42.4 mm at f/2.5, with a half field of 17.4156 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4572 from surface 1.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.4155585415 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.273 | 2.4 | 1.62299 / 58.12 |  |
| 2 | 38.011 | 8.834 | air |  |
| 3 | -648.29 | 4.29 | 1.7433 / 49.22 |  |
| 4 | -73.127 | 7.166 | air |  |
| 5 | infinity | 1.8 | 1.58913 / 61.25 |  |
| 6 | 36.735 | 12.253 | air |  |
| 7 | -30.275 | 1.8 | 1.62299 / 58.12 |  |
| 8 | -79.183 | 3.648 | air |  |
| 9 | -456.655 | 2 | 1.62004 / 36.3 |  |
| 10 | 64.469 | 0.01 | air |  |
| 11 | 64.469 | 8.179 | 1.6968 / 55.46 |  |
| 12 | -48.596 | 1.558 | air |  |
| 13 | 85.737 | 4.603 | 1.58913 / 61.25 |  |
| 14 | -168.973 | 36.958 | air |  |
| 15 | infinity | 6.508 | air | stop |
| 16 | -102.216 | 1.8 | 1.58913 / 61.25 |  |
| 17 | 40.278 | 5.039 | air |  |
| 18 | 50.357 | 4.254 | 1.7552 / 27.53 |  |
| 19 | -1343.602 | 4.129 | air |  |
| 20 | -214.698 | 2 | 1.6727 / 32.17 |  |
| 21 | 58.25 | 8.241 | air |  |
| 22 | 74.724 | 6.908 | 1.497 / 81.61 |  |
| 23 | -74.724 | 9.705 | air |  |
| 24 | 75.375 | 7.727 | 1.497 / 81.61 |  |
| 25 | -75.375 | 2.998 | air |  |
| 26 | -90.075 | 2.2 | 1.8061 / 40.72 |  |
| 27 | 57.072 | 4.947 | air |  |
| 28 | 136.801 | 6.432 | 1.497 / 81.61 |  |
| 29 | -73.054 | 0.3 | air |  |
| 30 | 61.236 | 7.331 | 1.497 / 81.61 |  |
| 31 | -155.644 | 9.5 | air |  |
| 32 | infinity | 70 | 1.5168 / 64.2 | plane plate |
| 33 | infinity | 3 | air |  |
| 34 | infinity | 3 | 1.50847 / 61.19 | plane plate |
| 35 | infinity | 2.8534 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.4 | mm | 0.17 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the largest image height, 13.3, the distance of the screen L, 4572, and the
  magnification B, -108.8. The half field is calculated from the image height and the focal length.
- The patent prints 3.000 from the last surface to the display. The paraxial image lies 2.8534
  behind it, and there it is sharp for all points of the field. So 2.8534 is used here.
- Comparison example of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
