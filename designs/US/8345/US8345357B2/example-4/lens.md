# Projection lens, 15 elements, 17.1 mm, f/2.5

- lens: US8345357B2/example-4
- source: US8345357B2
- example: Example 4, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.1
- f_number: 2.5
- half_field_deg: 32.5145
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Optical system, image projection apparatus including the
same and an image pickup device". It has 15 elements with spherical surfaces only. The focal length
is 17.1 mm at f/2.5, with a half field of 32.5145 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2438 from surface 1.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5145325091 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.577 | 3.2 | 1.6968 / 55.46 |  |
| 2 | 35.806 | 12.599 | air |  |
| 3 | 157.415 | 2.6 | 1.6968 / 55.46 |  |
| 4 | 52.294 | 23.11 | air |  |
| 5 | 251.239 | 8.088 | 1.7859 / 43.93 |  |
| 6 | -75.779 | 0.7 | air |  |
| 7 | 155.204 | 2.2 | 1.58913 / 61.25 |  |
| 8 | 35.478 | 13.511 | air |  |
| 9 | -76.268 | 4 | 1.58913 / 61.25 |  |
| 10 | 73.145 | 8.925 | air |  |
| 11 | 50.075 | 14 | 1.5168 / 64.2 |  |
| 12 | -30.345 | 0.01 | air |  |
| 13 | -30.345 | 3.344 | 1.7552 / 27.53 |  |
| 14 | -42.752 | 18.364 | air |  |
| 15 | -37.558 | 2.493 | 1.497 / 81.61 |  |
| 16 | 37.787 | 5.671 | air |  |
| 17 | 56.897 | 6.034 | 1.62004 / 36.3 |  |
| 18 | -83.594 | 31.155 | air |  |
| 19 | infinity | 30.375 | air | stop |
| 20 | 745.999 | 6.874 | 1.48749 / 70.44 |  |
| 21 | -35.966 | 3.772 | air |  |
| 22 | -30.668 | 2.007 | 1.8061 / 40.72 |  |
| 23 | -275.287 | 0.578 | air |  |
| 24 | 73.062 | 8.393 | 1.45847 / 67.72 |  |
| 25 | -48.29 | 0.5 | air |  |
| 26 | 198.979 | 2 | 1.7859 / 43.93 |  |
| 27 | 47.507 | 5.55 | air |  |
| 28 | 97.178 | 6.296 | 1.497 / 81.61 |  |
| 29 | -82.6 | 0.3 | air |  |
| 30 | 69.063 | 6.381 | 1.497 / 81.61 |  |
| 31 | -127.704 | 9.3 | air |  |
| 32 | infinity | 70 | 1.5168 / 64.2 | plane plate |
| 33 | infinity | 3 | air |  |
| 34 | infinity | 3 | 1.50847 / 61.19 | plane plate |
| 35 | infinity | 3.7987 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.1 | mm | 0.257 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the largest image height, 10.9, the distance of the screen L, 2438, and the
  magnification B, -145.1. The half field is calculated from the image height and the focal length.
- The patent prints 3.000 from the last surface to the display. The paraxial image lies 3.7987
  behind it, and there it is sharp for all points of the field. So 3.7987 is used here.
- The calculated focal length is 17.33, 1.3 % more than printed. All printed focal lengths of the
  single lenses agree with the table, so one of the spaces may be misprinted; the picture is sharp
  as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
