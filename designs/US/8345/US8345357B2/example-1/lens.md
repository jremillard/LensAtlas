# Projection lens, 14 elements, 28.8 mm, f/2.5

- lens: US8345357B2/example-1
- source: US8345357B2
- example: Example 1, in text.md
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
| 1 | 64.353 | 11.04 | 1.6515969 / 58.55 |  |
| 2 | 450.477 | 0.2 | air |  |
| 3 | 109.851 | 4.25 | 1.4969993 / 81.54 |  |
| 4 | 33.228 | 12.67 | air |  |
| 5 | -749.972 | 3.049 | 1.4969993 / 81.54 |  |
| 6 | 38.802 | 8.587 | air |  |
| 7 | -81.572 | 2.475 | 1.4969993 / 81.54 |  |
| 8 | 49.162 | 6.766 | air |  |
| 9 | -116.543 | 5.728 | 1.6515969 / 58.55 |  |
| 10 | -42.073 | 37.978 | air |  |
| 11 | 36.25 | 5.768 | 1.4874899 / 70.23 |  |
| 12 | -45.84 | 0.2 | air |  |
| 13 | infinity | 4.025 | air | stop |
| 14 | -30.796 | 1.581 | 1.5182289 / 58.9 |  |
| 15 | 31.905 | 1.738 | air |  |
| 16 | 29.252 | 6.684 | 1.45847 / 67.72 |  |
| 17 | -29.999 | 6.035 | air |  |
| 18 | -22.799 | 1.542 | 1.5182289 / 58.9 |  |
| 19 | 37.427 | 2.296 | air |  |
| 20 | 41.44 | 7.235 | 1.4969993 / 81.54 |  |
| 21 | -33.197 | 2.716 | air |  |
| 22 | 195.326 | 4.728 | 1.4969993 / 81.54 |  |
| 23 | -38.297 | 4.542 | air |  |
| 24 | -26.966 | 1.932 | 1.5182289 / 58.9 |  |
| 25 | 33.082 | 3.348 | air |  |
| 26 | 44.832 | 6.784 | 1.4969993 / 81.54 |  |
| 27 | -49.125 | 10.478 | air |  |
| 28 | 51.857 | 4.536 | 1.4969993 / 81.54 |  |
| 29 | -449.048 | 7.66 | air |  |
| 30 | infinity | 30 | 1.5168 / 64.2 | plane plate |
| 31 | infinity | 3 | air |  |
| 32 | infinity | 3 | 1.50847 / 61.19 | plane plate |
| 33 | infinity | 1.7511 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the largest image height, 12.3, the distance of the screen L, 314, and the
  magnification B, -13.1. The half field is calculated from the image height and the focal length.
- The patent prints 1.500 from the last surface to the display. The paraxial image lies 1.7511
  behind it, and there it is sharp for all points of the field. So 1.7511 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
