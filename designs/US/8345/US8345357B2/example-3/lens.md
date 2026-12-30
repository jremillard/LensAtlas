# Projection lens, 15 elements, 17.1 mm, f/2.5

- lens: US8345357B2/example-3
- source: US8345357B2
- example: Example 3, in text.md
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
| 1 | 73.292 | 3.2 | 1.6968 / 55.46 |  |
| 2 | 36.999 | 11.98 | air |  |
| 3 | 154.035 | 2.6 | 1.6968 / 55.46 |  |
| 4 | 48.822 | 28.462 | air |  |
| 5 | 694.482 | 7.023 | 1.7859 / 43.93 |  |
| 6 | -68.468 | 0.746 | air |  |
| 7 | 199.069 | 2.2 | 1.58913 / 61.25 |  |
| 8 | 38.594 | 16.82 | air |  |
| 9 | -108.823 | 2 | 1.58913 / 61.25 |  |
| 10 | 71.716 | 7.968 | air |  |
| 11 | 48.39 | 14 | 1.5168 / 64.2 |  |
| 12 | -31.239 | 0.01 | air |  |
| 13 | -31.239 | 3 | 1.7552 / 27.53 |  |
| 14 | -43.267 | 16.081 | air |  |
| 15 | -34.95 | 2.496 | 1.497 / 81.61 |  |
| 16 | 40.744 | 3.805 | air |  |
| 17 | 55.002 | 5.993 | 1.62004 / 36.3 |  |
| 18 | -91.034 | 32.163 | air |  |
| 19 | infinity | 31.325 | air | stop |
| 20 | -6287.043 | 5.95 | 1.45847 / 67.72 |  |
| 21 | -36.537 | 3.816 | air |  |
| 22 | -30.792 | 2.011 | 1.8061 / 40.72 |  |
| 23 | -199.818 | 0.526 | air |  |
| 24 | 82.433 | 7.961 | 1.497 / 81.61 |  |
| 25 | -49.467 | 0.5 | air |  |
| 26 | 134.001 | 2 | 1.7859 / 43.93 |  |
| 27 | 46.71 | 5.777 | air |  |
| 28 | 99.55 | 6.168 | 1.497 / 81.61 |  |
| 29 | -85.822 | 0.3 | air |  |
| 30 | 72.374 | 6.149 | 1.497 / 81.61 |  |
| 31 | -135.245 | 9.3 | air |  |
| 32 | infinity | 70 | 1.5168 / 64.2 | plane plate |
| 33 | infinity | 3 | air |  |
| 34 | infinity | 3 | 1.50847 / 61.19 | plane plate |
| 35 | infinity | 2.6458 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.1 | mm | 0.0684 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the largest image height, 10.9, the distance of the screen L, 2438, and the
  magnification B, -145.1. The half field is calculated from the image height and the focal length.
- The patent prints 3.000 from the last surface to the display. The paraxial image lies 2.6458
  behind it, and there it is sharp for all points of the field. So 2.6458 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
