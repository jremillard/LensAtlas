# Projection zoom lens, 20 elements, 26.074 to 39.029 mm, f/2.309 to 2.6

- lens: US10168602B2/example-2
- source: US10168602B2
- example: Example 2, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 26.074 to 39.029
- f_number: 2.309 to 2.6
- half_field_deg: 26.869 to 18.172
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection optical system and projector".
It has 20 elements with spherical surfaces only. The focal length is 26.074 to 39.029 mm at f/2.309
to 2.6, with a half field of 26.869 to 18.172 degrees. The table gives 3 positions.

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
| 1 | 26.074 | 2.309 | 26.869 | 18.353 | 48.639 | 3.255 | 28.322 | 2 | 3140 |
| 2 | 32.601 | 2.455 | 21.648 | 24.286 | 24.71 | 21.251 | 14.506 | 15.816 | 3140 |
| 3 | 39.029 | 2.6 | 18.172 | 19.606 | 13.891 | 36.749 | 2 | 28.322 | 3140 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.442 | 2.8 | 1.63854 / 55.45 |  |
| 2 | 43.519 | 9.886 | air |  |
| 3 | -701.017 | 2.5 | 1.497 / 81.61 |  |
| 4 | 64.293 | 9.86 | air |  |
| 5 | -110.31 | 2.4 | 1.497 / 81.61 |  |
| 6 | 131.179 | 0.589 | air |  |
| 7 | 80.027 | 12.376 | 1.54072 / 47.20 |  |
| 8 | -69.901 | 1.712 | air |  |
| 9 | -123.849 | 3.5 | 1.56883 / 56.04 |  |
| 10 | 367.356 | 7.807 | air |  |
| 11 | -142.126 | 3.6 | 1.7552 / 27.53 |  |
| 12 | 129.418 | 2.639 | air |  |
| 13 | 145.534 | 9.968 | 1.83481 / 42.72 |  |
| 14 | -93.214 | d14 | air |  |
| 15 | -142.803 | 3.8 | 1.58144 / 40.89 |  |
| 16 | 81.385 | 3.867 | air |  |
| 17 | 125.083 | 7.183 | 1.90366 / 31.31 |  |
| 18 | -1195.211 | d18 | air |  |
| 19 | 84.178 | 9.104 | 1.59282 / 68.62 |  |
| 20 | -293.893 | d20 | air |  |
| 21 | -165.934 | 2.1 | 1.437 / 95.10 |  |
| 22 | 92.595 | 2.933 | air |  |
| 23 | 113.474 | 4.237 | 1.6727 / 32.17 |  |
| 24 | 408.343 | 3.448 | air |  |
| 25 | infinity | d25 | air | stop |
| 26 | 90.826 | 8.198 | 1.437 / 95.10 |  |
| 27 | -96.717 | 3.937 | air |  |
| 28 | -78.872 | 3.4 | 1.7859 / 43.93 |  |
| 29 | 57.836 | 2.141 | air |  |
| 30 | 56.539 | 11.593 | 1.437 / 95.10 |  |
| 31 | -69.419 | 0.3 | air |  |
| 32 | 34.114 | 16.06 | 1.437 / 95.10 |  |
| 33 | -151.49 | 13.384 | air |  |
| 34 | -46.849 | 2.2 | 1.6968 / 55.46 |  |
| 35 | 36.076 | 5.47 | air |  |
| 36 | 59.051 | 8.941 | 1.497 / 81.61 |  |
| 37 | -83.223 | d37 | air |  |
| 38 | 89.286 | 5.533 | 1.497 / 81.61 |  |
| 39 | infinity | 0.3 | air |  |
| 40 | 90.061 | 6.445 | 1.59282 / 68.62 |  |
| 41 | infinity | 17.972 | air |  |
| 42 | infinity | 25.4 | 1.5168 / 64.20 | plane plate |
| 43 | infinity | 2 | air |  |
| 44 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 45 | infinity | 0.483 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.074 | mm | 0.104 | printed | Table 2 |
| f_2 | focal length | position 2 | 32.601 | mm | 0.13 | printed | Table 2 |
| f_3 | focal length | position 3 | 39.029 | mm | 0.156 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
