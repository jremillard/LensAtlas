# Projection lens, 15 elements, 42.4 mm, f/2.5

- lens: US8345357B2/example-6
- source: US8345357B2
- example: Example 6, in text.md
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
| 1 | 110.415 | 2.4 | 1.62299 / 58.12 |  |
| 2 | 37.258 | 8.758 | air |  |
| 3 | -1641.382 | 4.473 | 1.7433 / 49.22 |  |
| 4 | -73.872 | 7.966 | air |  |
| 5 | infinity | 2.477 | 1.58913 / 61.25 |  |
| 6 | 34.291 | 11.282 | air |  |
| 7 | -29.398 | 2.229 | 1.62299 / 58.12 |  |
| 8 | -82.521 | 2.166 | air |  |
| 9 | -993.445 | 2 | 1.62004 / 36.3 |  |
| 10 | 55.505 | 0.01 | air |  |
| 11 | 55.505 | 8.85 | 1.6968 / 55.46 |  |
| 12 | -46.766 | 1.025 | air |  |
| 13 | 87.52 | 4.618 | 1.58913 / 61.25 |  |
| 14 | -160.176 | 37.379 | air |  |
| 15 | infinity | 4.399 | air | stop |
| 16 | -104.346 | 1.8 | 1.58913 / 61.25 |  |
| 17 | 40.945 | 5.185 | air |  |
| 18 | 51.217 | 6.044 | 1.7552 / 27.53 |  |
| 19 | -3122.804 | 6.41 | air |  |
| 20 | -191.868 | 2 | 1.6727 / 32.17 |  |
| 21 | 57.653 | 7.147 | air |  |
| 22 | 70.038 | 7.292 | 1.497 / 81.61 |  |
| 23 | -70.038 | 7.403 | air |  |
| 24 | 72.603 | 8.317 | 1.45847 / 67.72 |  |
| 25 | -72.603 | 3.021 | air |  |
| 26 | -85.577 | 2.2 | 1.8061 / 40.72 |  |
| 27 | 57.083 | 4.531 | air |  |
| 28 | 115.818 | 6.961 | 1.497 / 81.61 |  |
| 29 | -68.794 | 0.3 | air |  |
| 30 | 60.065 | 7.254 | 1.497 / 81.61 |  |
| 31 | -173.902 | 9.625 | air |  |
| 32 | infinity | 70 | 1.5168 / 64.2 | plane plate |
| 33 | infinity | 3 | air |  |
| 34 | infinity | 3 | 1.50847 / 61.19 | plane plate |
| 35 | infinity | 2.8463 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.4 | mm | 0.17 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the largest image height, 13.3, the distance of the screen L, 4572, and the
  magnification B, -108.8. The half field is calculated from the image height and the focal length.
- The patent prints 3.000 from the last surface to the display. The paraxial image lies 2.8463
  behind it, and there it is sharp for all points of the field. So 2.8463 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
