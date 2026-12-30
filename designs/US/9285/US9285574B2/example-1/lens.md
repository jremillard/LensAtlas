# Projection zoom lens, 19 elements, 1.522 to 1 mm, f/2.5 to 2.418

- lens: US9285574B2/example-1
- source: US9285574B2
- example: Example 1, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.522 to 1
- f_number: 2.5 to 2.418
- half_field_deg: 20.44 to 29.57
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Variable magnification projection optical
system and image projection apparatus". It has 19 elements with spherical surfaces only. The focal
length is 1.522 to 1 mm at f/2.5 to 2.418, with a half field of 20.44 to 29.57 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d16 | d18 | d25 | d37 | d43 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.522 | 2.5 | 20.44 | 0.273 | 1.793 | 1.048 | 1.201 | 1.115 | 1.518 | 0.014 |
| 2 | 1.234 | 2.448 | 24.7 | 0.273 | 2.681 | 0.699 | 0.662 | 1.768 | 0.866 | 0.015 |
| 3 | 1 | 2.418 | 29.57 | 0.273 | 3.76 | 0.051 | 0.231 | 2.263 | 0.37 | 0.015 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.362 | 0.431 | 1.5168 / 64.20 |  |
| 2 | 36.099 | 0.028 | air |  |
| 3 | 3.804 | 0.159 | 1.72342 / 37.99 |  |
| 4 | 2.054 | 0.434 | air |  |
| 5 | 6.595 | 0.131 | 1.497 / 81.61 |  |
| 6 | 2.358 | 0.363 | air |  |
| 7 | infinity | 0.114 | 1.497 / 81.61 |  |
| 8 | 3.294 | 0.479 | air |  |
| 9 | -2.49 | 0.108 | 1.69895 / 30.05 |  |
| 10 | infinity | d10 | air |  |
| 11 | -3.77 | 0.179 | 1.64769 / 33.84 |  |
| 12 | -2.155 | d12 | air |  |
| 13 | 9.862 | 0.103 | 1.72825 / 28.32 |  |
| 14 | 3.516 | 0.057 | air |  |
| 15 | 3.517 | 0.275 | 1.5168 / 64.20 |  |
| 16 | -5.872 | d16 | air |  |
| 17 | 4.94 | 0.173 | 1.8061 / 33.27 |  |
| 18 | -11.784 | d18 | air |  |
| 19 | -3.722 | 0.08 | 1.497 / 81.61 |  |
| 20 | 2.179 | 0.298 | air |  |
| 21 | -2.517 | 0.084 | 1.437 / 95.10 |  |
| 22 | -10.727 | 0.382 | air |  |
| 23 | 4.525 | 0.243 | 1.54072 / 47.20 |  |
| 24 | -3.225 | 0.113 | air |  |
| 25 | infinity | d25 | air | stop |
| 26 | infinity | 0.21 | 1.437 / 95.10 |  |
| 27 | -2.15 | 0.092 | air |  |
| 28 | -1.933 | 0.084 | 1.8061 / 40.73 |  |
| 29 | infinity | 0.086 | air |  |
| 30 | 7.108 | 0.206 | 1.437 / 95.10 |  |
| 31 | -3.633 | 0.317 | air |  |
| 32 | 5.414 | 0.239 | 1.497 / 81.61 |  |
| 33 | -3.755 | 0.028 | air |  |
| 34 | infinity | 0.093 | 1.8061 / 40.73 |  |
| 35 | 2.49 | 0.143 | air |  |
| 36 | 4.738 | 0.2 | 1.497 / 81.61 |  |
| 37 | -5.893 | d37 | air |  |
| 38 | 2.685 | 0.225 | 1.497 / 81.61 |  |
| 39 | -48.402 | 0.511 | air |  |
| 40 | infinity | 3.305 | 1.5168 / 64.20 | plane plate |
| 41 | infinity | 0.142 | air |  |
| 42 | infinity | 0.085 | 1.48749 / 70.44 | plane plate |
| 43 | infinity | d43 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.522 | mm | 0.0152 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.234 | mm | 0.0123 | printed | Table 1 |
| f_3 | focal length | position 3 | 1 | mm | 0.01 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length at the wide end (the last position) is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
