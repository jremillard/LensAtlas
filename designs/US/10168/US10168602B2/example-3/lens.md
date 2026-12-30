# Projection zoom lens, 20 elements, 26.319 to 39.244 mm, f/2.336 to 2.6

- lens: US10168602B2/example-3
- source: US10168602B2
- example: Example 3, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 26.319 to 39.244
- f_number: 2.336 to 2.6
- half_field_deg: 27.374 to 18.35
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection optical system and projector".
It has 20 elements with spherical surfaces only. The focal length is 26.319 to 39.244 mm at f/2.336
to 2.6, with a half field of 27.374 to 18.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d18 | d20 | d25 | d37 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 26.319 | 2.336 | 27.374 | 23.933 | 36.028 | 3.551 | 26.498 | 2 | 3140 |
| 2 | 32.83 | 2.468 | 21.934 | 27.077 | 13.544 | 20.591 | 14.428 | 16.371 | 3140 |
| 3 | 39.244 | 2.6 | 18.35 | 18.926 | 4.819 | 34.91 | 3.674 | 29.681 | 3140 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.186 | 3.8 | 1.63854 / 55.45 |  |
| 2 | 39.427 | 10.663 | air |  |
| 3 | -244.703 | 2.5 | 1.497 / 81.61 |  |
| 4 | 70.3 | 11.139 | air |  |
| 5 | -89.64 | 3.4 | 1.497 / 81.61 |  |
| 6 | 168.419 | 1.803 | air |  |
| 7 | 74.728 | 12.656 | 1.54072 / 47.20 |  |
| 8 | -64.714 | 4.009 | air |  |
| 9 | -56.871 | 3.5 | 1.56883 / 56.04 |  |
| 10 | -145.515 | 7.896 | air |  |
| 11 | -167.658 | 3.6 | 1.7552 / 27.53 |  |
| 12 | 110.667 | 3.486 | air |  |
| 13 | 166.833 | 9.659 | 1.83481 / 42.72 |  |
| 14 | -98.379 | d14 | air |  |
| 15 | -280.303 | 3.8 | 1.58144 / 40.89 |  |
| 16 | 76.68 | 3.792 | air |  |
| 17 | 109.197 | 6.313 | 1.90366 / 31.31 |  |
| 18 | 911.781 | d18 | air |  |
| 19 | 77.5 | 9.262 | 1.59282 / 68.62 |  |
| 20 | -373.518 | d20 | air |  |
| 21 | -137.73 | 2.1 | 1.437 / 95.10 |  |
| 22 | 112.417 | 3.66 | air |  |
| 23 | 310.249 | 4.229 | 1.6727 / 32.17 |  |
| 24 | -318.429 | 3 | air |  |
| 25 | infinity | d25 | air | stop |
| 26 | 112.265 | 7.836 | 1.437 / 95.10 |  |
| 27 | -71.987 | 3.685 | air |  |
| 28 | -65.51 | 2.4 | 1.7859 / 43.93 |  |
| 29 | 65.515 | 2.683 | air |  |
| 30 | 65.454 | 12.084 | 1.437 / 95.10 |  |
| 31 | -66.412 | 0.3 | air |  |
| 32 | 36.753 | 14.304 | 1.437 / 95.10 |  |
| 33 | -152.48 | 13.78 | air |  |
| 34 | -56.527 | 2.2 | 1.6968 / 55.46 |  |
| 35 | 36.726 | 4.945 | air |  |
| 36 | 51.622 | 8.632 | 1.497 / 81.61 |  |
| 37 | -152.449 | d37 | air |  |
| 38 | 89.286 | 6.098 | 1.497 / 81.61 |  |
| 39 | infinity | 0.608 | air |  |
| 40 | 90.889 | 6.58 | 1.59282 / 68.62 |  |
| 41 | infinity | 20.339 | air |  |
| 42 | infinity | 25.4 | 1.5168 / 64.20 | plane plate |
| 43 | infinity | 2 | air |  |
| 44 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 45 | infinity | 0.483 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.319 | mm | 0.105 | printed | Table 3 |
| f_2 | focal length | position 2 | 32.83 | mm | 0.131 | printed | Table 3 |
| f_3 | focal length | position 3 | 39.244 | mm | 0.157 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
