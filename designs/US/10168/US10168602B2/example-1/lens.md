# Projection zoom lens, 20 elements, 26.325 to 39.235 mm, f/2.326 to 2.6

- lens: US10168602B2/example-1
- source: US10168602B2
- example: Example 1, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 26.325 to 39.235
- f_number: 2.326 to 2.6
- half_field_deg: 27.385 to 18.349
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection optical system and projector".
It has 20 elements with spherical surfaces only. The focal length is 26.325 to 39.235 mm at f/2.326
to 2.6, with a half field of 27.385 to 18.349 degrees. The table gives 3 positions.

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
| 1 | 26.325 | 2.326 | 27.385 | 23.292 | 34.246 | 3.787 | 28.534 | 2 | 3140 |
| 2 | 32.831 | 2.462 | 21.936 | 23.797 | 14.926 | 22.602 | 14.813 | 15.721 | 3140 |
| 3 | 39.235 | 2.6 | 18.349 | 15.124 | 7.512 | 38.69 | 2.179 | 28.355 | 3140 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.394 | 3.8 | 1.63854 / 55.45 |  |
| 2 | 42.278 | 10.276 | air |  |
| 3 | -273.408 | 2.5 | 1.497 / 81.61 |  |
| 4 | 61.727 | 10.245 | air |  |
| 5 | -84.659 | 3.4 | 1.497 / 81.61 |  |
| 6 | 140.604 | 0.727 | air |  |
| 7 | 65.491 | 13.296 | 1.54072 / 47.20 |  |
| 8 | -59.009 | 4.147 | air |  |
| 9 | -50.544 | 3.5 | 1.56883 / 56.04 |  |
| 10 | -144.955 | 6.434 | air |  |
| 11 | -197.517 | 3.6 | 1.7552 / 27.53 |  |
| 12 | 89.365 | 3.45 | air |  |
| 13 | 133.162 | 9.921 | 1.83481 / 42.72 |  |
| 14 | -100.099 | d14 | air |  |
| 15 | -205.639 | 3.8 | 1.58144 / 40.89 |  |
| 16 | 79.55 | 3.759 | air |  |
| 17 | 115.198 | 7.086 | 1.90366 / 31.31 |  |
| 18 | 2630.402 | d18 | air |  |
| 19 | 82.718 | 9.179 | 1.59282 / 68.62 |  |
| 20 | -297.238 | d20 | air |  |
| 21 | -114.936 | 2.1 | 1.437 / 95.10 |  |
| 22 | 126.698 | 3.9 | air |  |
| 23 | 1461.48 | 4.186 | 1.6727 / 32.17 |  |
| 24 | -176.075 | 3 | air |  |
| 25 | infinity | d25 | air | stop |
| 26 | 102.856 | 7.777 | 1.437 / 95.10 |  |
| 27 | -79.801 | 3.669 | air |  |
| 28 | -73.068 | 2.4 | 1.7859 / 43.93 |  |
| 29 | 65.569 | 3.596 | air |  |
| 30 | 67.351 | 12.291 | 1.437 / 95.10 |  |
| 31 | -68.055 | 0.3 | air |  |
| 32 | 37.161 | 15.685 | 1.437 / 95.10 |  |
| 33 | -142.175 | 13.086 | air |  |
| 34 | -56.284 | 2.2 | 1.6968 / 55.46 |  |
| 35 | 37.053 | 4.979 | air |  |
| 36 | 51.917 | 8.761 | 1.497 / 81.61 |  |
| 37 | -153.91 | d37 | air |  |
| 38 | 89.286 | 6.663 | 1.497 / 81.61 |  |
| 39 | infinity | 0.388 | air |  |
| 40 | 93.824 | 6.452 | 1.59282 / 68.62 |  |
| 41 | infinity | 20.337 | air |  |
| 42 | infinity | 25.4 | 1.5168 / 64.20 | plane plate |
| 43 | infinity | 2 | air |  |
| 44 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 45 | infinity | 0.483 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.325 | mm | 0.105 | printed | Table 1 |
| f_2 | focal length | position 2 | 32.831 | mm | 0.131 | printed | Table 1 |
| f_3 | focal length | position 3 | 39.235 | mm | 0.157 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
