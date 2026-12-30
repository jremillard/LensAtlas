# Projection lens, 14 elements, 28.8 mm, f/2.5

- lens: US8345357B2/comparison-example-1
- source: US8345357B2
- example: Comparison example 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.8
- f_number: 2.5
- half_field_deg: 23.1265
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Optical system, image projection apparatus including the
same and an image pickup device". It has 14 elements with spherical surfaces only. The focal length
is 28.8 mm at f/2.5, with a half field of 23.1265 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 314 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.1265203887 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.332 | 10.816 | 1.651597 / 58.55 |  |
| 2 | 496.073 | 0.2 | air |  |
| 3 | 115.551 | 5.092 | 1.496999 / 81.54 |  |
| 4 | 33.232 | 12.819 | air |  |
| 5 | -371.754 | 3.018 | 1.496999 / 81.54 |  |
| 6 | 41.485 | 7.978 | air |  |
| 7 | -94.879 | 2.477 | 1.496999 / 81.54 |  |
| 8 | 49.847 | 6.788 | air |  |
| 9 | -109.702 | 5.556 | 1.651597 / 58.55 |  |
| 10 | -42.704 | 37.314 | air |  |
| 11 | 34.776 | 7.252 | 1.48749 / 70.23 |  |
| 12 | -45.757 | 0.21 | air |  |
| 13 | infinity | 4.111 | air | stop |
| 14 | -29.032 | 1.556 | 1.518229 / 58.9 |  |
| 15 | 31.2 | 1.889 | air |  |
| 16 | 30.047 | 6.601 | 1.48749 / 70.23 |  |
| 17 | -29.031 | 5.907 | air |  |
| 18 | -22.825 | 1.538 | 1.518229 / 58.9 |  |
| 19 | 36.027 | 2.291 | air |  |
| 20 | 39.665 | 7.146 | 1.496999 / 81.54 |  |
| 21 | -34.38 | 2.494 | air |  |
| 22 | 272.445 | 4.498 | 1.496999 / 81.54 |  |
| 23 | -38.27 | 4.579 | air |  |
| 24 | -26.617 | 1.921 | 1.518229 / 58.9 |  |
| 25 | 33.968 | 3.405 | air |  |
| 26 | 47.573 | 6.586 | 1.496999 / 81.54 |  |
| 27 | -49.138 | 8.553 | air |  |
| 28 | 53.125 | 4.764 | 1.496999 / 81.54 |  |
| 29 | -231.356 | 7.66 | air |  |
| 30 | infinity | 30 | 1.5168 / 64.2 | plane plate |
| 31 | infinity | 3 | air |  |
| 32 | infinity | 3 | 1.50847 / 61.19 | plane plate |
| 33 | infinity | 1.7289 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.288 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the largest image height, 12.3, the distance of the screen L, 314, and the
  magnification B, -13.1. The half field is calculated from the image height and the focal length.
- The patent prints 1.500 from the last surface to the display. The paraxial image lies 1.7289
  behind it, and there it is sharp for all points of the field. So 1.7289 is used here.
- Comparison example of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
