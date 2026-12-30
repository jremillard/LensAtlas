# Projection lens, 15 elements, 42.4 mm, f/2.5

- lens: US8345357B2/example-7
- source: US8345357B2
- example: Example 7, in text.md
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
| 1 | 118.829 | 2.4 | 1.62299 / 58.12 |  |
| 2 | 37.042 | 8.244 | air |  |
| 3 | 593.025 | 4.894 | 1.7433 / 49.22 |  |
| 4 | -76.656 | 7.627 | air |  |
| 5 | infinity | 2.792 | 1.58913 / 61.25 |  |
| 6 | 33.014 | 11.285 | air |  |
| 7 | -28.745 | 2.8 | 1.62299 / 58.12 |  |
| 8 | -91.622 | 1.896 | air |  |
| 9 | -766.965 | 2 | 1.62004 / 36.3 |  |
| 10 | 54.506 | 0.01 | air |  |
| 11 | 54.506 | 9.187 | 1.6968 / 55.46 |  |
| 12 | -44.154 | 1 | air |  |
| 13 | 84.903 | 4.451 | 1.58913 / 61.25 |  |
| 14 | -201.43 | 40.443 | air |  |
| 15 | infinity | 4.051 | air | stop |
| 16 | -94.139 | 1.8 | 1.58913 / 61.25 |  |
| 17 | 42.959 | 4.838 | air |  |
| 18 | 52.565 | 4.131 | 1.7552 / 27.53 |  |
| 19 | -1135.575 | 6.53 | air |  |
| 20 | -162.677 | 2 | 1.6727 / 32.17 |  |
| 21 | 54.801 | 4.528 | air |  |
| 22 | 61.693 | 8.132 | 1.45847 / 67.72 |  |
| 23 | -61.693 | 7.452 | air |  |
| 24 | 67.072 | 8.602 | 1.45847 / 67.72 |  |
| 25 | -67.072 | 3.107 | air |  |
| 26 | -75.577 | 2.2 | 1.8061 / 40.72 |  |
| 27 | 57.49 | 4.209 | air |  |
| 28 | 100.835 | 7.635 | 1.497 / 81.61 |  |
| 29 | -62.605 | 0.394 | air |  |
| 30 | 59.356 | 7.038 | 1.497 / 81.61 |  |
| 31 | -212.198 | 9.845 | air |  |
| 32 | infinity | 70 | 1.5168 / 64.2 | plane plate |
| 33 | infinity | 3 | air |  |
| 34 | infinity | 3 | 1.50847 / 61.19 | plane plate |
| 35 | infinity | 2.8521 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.4 | mm | 0.17 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the largest image height, 13.3, the distance of the screen L, 4572, and the
  magnification B, -108.8. The half field is calculated from the image height and the focal length.
- The patent prints 3.000 from the last surface to the display. The paraxial image lies 2.8521
  behind it, and there it is sharp for all points of the field. So 2.8521 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
