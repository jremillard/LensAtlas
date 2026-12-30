# Zoom lens, 22 elements, 72.08 to 291.3 mm, f/4.6 to 5.9

- lens: US11287620B2/table-5
- source: US11287620B2
- example: Table 5, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.08 to 291.3
- f_number: 4.6 to 5.9
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 22 elements with spherical surfaces only. The focal length is 72.08 to 291.3 mm at
f/4.6 to 5.9, with a half field of 16.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d18 | d24 | d33 | d39 | d41 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.08 | 4.6 | 16.3 | 2.95 | 22.612 | 4.607 | 26.459 | 43.018 | 1.004144 |
| 2 | 135 | 5.1 | 8.15 | 26.251 | 14.011 | 13.208 | 17.858 | 51.619 | 1.00364 |
| 3 | 291.3 | 5.9 | 16.3 | 44.619 | 2 | 25.219 | 5.847 | 63.631 | 0.997037 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.763 | 4.5 | 1.48749 / 70.2 | element 1 |
| 2 | -4443.525 | 0.2 | air |  |
| 3 | 68.823 | 1.95 | 1.85883 / 30 | element 2 |
| 4 | 49.243 | 8.4 | 1.497 / 81.6 | element 3 |
| 5 | 688.357 | d5 | air |  |
| 6 | 81.37 | 1.34 | 1.83481 / 42.7 | element 4 |
| 7 | 37.593 | 6.1 | 1.5941 / 60.5 | element 5 |
| 8 | 858.649 | 3 | air |  |
| 9 | -236.261 | 1 | 1.6516 / 58.5 | element 6 |
| 10 | 24.526 | 1.4 | air |  |
| 11 | 24.395 | 2.6 | 1.7552 / 27.5 | element 7 |
| 12 | 38.249 | 16.46 | air |  |
| 13 | -221.191 | 1 | 1.91082 / 35.2 | element 8 |
| 14 | 122.37 | 2 | air |  |
| 15 | -118.823 | 3.4 | 1.62004 / 36.3 | element 9 |
| 16 | -37.301 | 1.2 | 1.8707 / 40.7 | element 10 |
| 17 | 33.219 | 2.9 | 1.89286 / 20.4 | element 11 |
| 18 | 288.78 | d18 | air |  |
| 19 | infinity | 2 | air | stop |
| 20 | 438.709 | 3.93 | 1.804 / 46.5 | element 12 |
| 21 | -56.933 | 0.2 | air |  |
| 22 | 31.295 | 6.26 | 1.53775 / 74.7 | element 13 |
| 23 | -45.961 | 1.2 | 1.8081 / 22.8 | element 14 |
| 24 | -390.14 | d24 | air |  |
| 25 | -73.691 | 1 | 2.0509 / 26.9 | element 15 |
| 26 | 74.99 | 3.04 | 1.497 / 81.6 | element 16 |
| 27 | -81.076 | 0.2 | air |  |
| 28 | 40.313 | 3 | 1.8061 / 33.3 | element 17 |
| 29 | -193.599 | 2 | air |  |
| 30 | 276.35 | 1.8 | 1.84666 / 23.8 | element 18 |
| 31 | -54.629 | 1.2 | air |  |
| 32 | -46.398 | 0.95 | 1.7725 / 49.6 | element 19 |
| 33 | 38.565 | d33 | air |  |
| 34 | 134.664 | 2.9 | 1.68893 / 31.1 | element 20 |
| 35 | -51.606 | 3.28 | air |  |
| 36 | -23.022 | 1.15 | 1.95375 / 32.3 | element 21 |
| 37 | -135.545 | 0.2 | air |  |
| 38 | -460.628 | 2.9 | 1.56732 / 42.8 | element 22 |
| 39 | -47.532 | d39 | air |  |
| 40 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.08 | mm | 0.288 | printed | lens table of Table 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 45.01 | mm | 0.18 | printed | lens table of Table 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 16.3 deg, position 1 | 21.64 | mm | 0.433 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Table 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 53.61 | mm | 0.214 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 291.3 | mm | 1.17 | printed | lens table of Table 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 65.62 | mm | 0.262 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
