# Projection lens, 15 elements, 42.4 mm, f/2.5

- lens: US8345357B2/example-5
- source: US8345357B2
- example: Example 5, in text.md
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
| 1 | 110.289 | 2.4 | 1.62299 / 58.12 |  |
| 2 | 37.759 | 8.293 | air |  |
| 3 | -3413.137 | 4.516 | 1.7433 / 49.22 |  |
| 4 | -71.883 | 5.349 | air |  |
| 5 | infinity | 1.8 | 1.58913 / 61.25 |  |
| 6 | 37.628 | 12.536 | air |  |
| 7 | -29.925 | 2.8 | 1.62299 / 58.12 |  |
| 8 | -83.33 | 3.271 | air |  |
| 9 | -318.438 | 3.308 | 1.62004 / 36.3 |  |
| 10 | 67.978 | 0.01 | air |  |
| 11 | 67.978 | 8.027 | 1.6968 / 55.46 |  |
| 12 | -48.533 | 1 | air |  |
| 13 | 82.672 | 4.443 | 1.58913 / 61.25 |  |
| 14 | -217.875 | 39.605 | air |  |
| 15 | infinity | 5.923 | air | stop |
| 16 | -94.694 | 1.8 | 1.58913 / 61.25 |  |
| 17 | 41.394 | 4.47 | air |  |
| 18 | 50.378 | 4.455 | 1.7552 / 27.53 |  |
| 19 | -1548.447 | 4.512 | air |  |
| 20 | -214.785 | 2 | 1.6727 / 32.17 |  |
| 21 | 56.061 | 6.462 | air |  |
| 22 | 68.281 | 7.451 | 1.45847 / 67.72 |  |
| 23 | -68.281 | 7.461 | air |  |
| 24 | 69.343 | 9.761 | 1.497 / 81.61 |  |
| 25 | -69.343 | 3.089 | air |  |
| 26 | -78.977 | 2.2 | 1.8061 / 40.72 |  |
| 27 | 57.228 | 4.5 | air |  |
| 28 | 114.685 | 7.055 | 1.497 / 81.61 |  |
| 29 | -67.444 | 0.419 | air |  |
| 30 | 61.878 | 7.107 | 1.497 / 81.61 |  |
| 31 | -172.483 | 9.5 | air |  |
| 32 | infinity | 70 | 1.5168 / 64.2 | plane plate |
| 33 | infinity | 3 | air |  |
| 34 | infinity | 3 | 1.50847 / 61.19 | plane plate |
| 35 | infinity | 2.8503 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.4 | mm | 0.17 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the largest image height, 13.3, the distance of the screen L, 4572, and the
  magnification B, -108.8. The half field is calculated from the image height and the focal length.
- The patent prints 3.000 from the last surface to the display. The paraxial image lies 2.8503
  behind it, and there it is sharp for all points of the field. So 2.8503 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
