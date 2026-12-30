# Projection lens, 14 elements, 28.8 mm, f/2.5

- lens: US8345357B2/example-2
- source: US8345357B2
- example: Example 2, in text.md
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
| 1 | 65.15 | 10.902 | 1.6515969 / 58.55 |  |
| 2 | 451.927 | 0.2 | air |  |
| 3 | 100.947 | 4.553 | 1.4969993 / 81.54 |  |
| 4 | 34.292 | 11.954 | air |  |
| 5 | -2030.126 | 3.044 | 1.4969993 / 81.54 |  |
| 6 | 33.845 | 9.203 | air |  |
| 7 | -81.997 | 2.449 | 1.4969993 / 81.54 |  |
| 8 | 49.841 | 6.578 | air |  |
| 9 | -121.807 | 5.742 | 1.6515969 / 58.55 |  |
| 10 | -42.042 | 36.852 | air |  |
| 11 | 36.014 | 5.428 | 1.45847 / 67.72 |  |
| 12 | -43.472 | 0.2 | air |  |
| 13 | infinity | 3.968 | air | stop |
| 14 | -31.205 | 1.574 | 1.5182289 / 58.9 |  |
| 15 | 31.884 | 1.717 | air |  |
| 16 | 29.048 | 6.601 | 1.45847 / 67.72 |  |
| 17 | -31.093 | 6.181 | air |  |
| 18 | -22.62 | 1.55 | 1.5182289 / 58.9 |  |
| 19 | 39.739 | 2.297 | air |  |
| 20 | 44.319 | 7.292 | 1.4969993 / 81.54 |  |
| 21 | -31.951 | 2.983 | air |  |
| 22 | 149.24 | 5.021 | 1.4969993 / 81.54 |  |
| 23 | -38.008 | 4.586 | air |  |
| 24 | -26.818 | 1.947 | 1.5182289 / 58.9 |  |
| 25 | 33.329 | 3.221 | air |  |
| 26 | 43.691 | 6.795 | 1.4969993 / 81.54 |  |
| 27 | -50.901 | 11.275 | air |  |
| 28 | 51.07 | 4.442 | 1.4969993 / 81.54 |  |
| 29 | -802.672 | 7.66 | air |  |
| 30 | infinity | 30 | 1.5168 / 64.2 | plane plate |
| 31 | infinity | 3 | air |  |
| 32 | infinity | 3 | 1.50847 / 61.19 | plane plate |
| 33 | infinity | 1.7878 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the largest image height, 12.3, the distance of the screen L, 314, and the
  magnification B, -13.1. The half field is calculated from the image height and the focal length.
- The patent prints 1.500 from the last surface to the display. The paraxial image lies 1.7878
  behind it, and there it is sharp for all points of the field. So 1.7878 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
