# Zoom lens, 19 elements, 72 to 193.99 mm

- lens: US12504610B2/example-1
- source: US12504610B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 193.99
- f_number: not given
- half_field_deg: 17.08 to 6.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 19 elements with spherical surfaces only. The
focal length is 72 to 193.99 mm, with a half field of 17.08 to 6.16 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d22 | d24 | d27 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72 | not given | 17.079 | 3.55932 | 36.3561 | 1.86104 | 2.50539 | 11.711 | 15.058 | 23.87795 | 9.73607 |
| 2 | 123 | not given | 9.7854 | 39.103 | 19.9769 | 3.7562 | 2.4 | 9.41711 | 17.468 | 16.29295 | 17.32302 |
| 3 | 193.99 | not given | 6.1564 | 61.1932 | 1.08809 | 7.53637 | 8.87949 | 1.95377 | 18.4803 | 8.50055 | 25.1059 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 1.99 | 1.834 / 37.18 | element 1 |
| 2 | 105.771 | 8.57 | 1.497 / 81.61 | element 2 |
| 3 | -149.176 | 0.1 | air |  |
| 4 | 69.0714 | 5.76 | 1.497 / 81.61 | element 3 |
| 5 | 195.431 | d5 | air |  |
| 6 | -95.4875 | 1.39 | 1.7725 / 49.61 | element 4 |
| 7 | 60.8786 | 1.6 | air |  |
| 8 | 134.479 | 1.29 | 1.603 / 65.4 | element 5 |
| 9 | 40.9439 | 2.64 | 2.00069 / 25.46 | element 6 |
| 10 | 100.515 | d10 | air |  |
| 11 | 60.695 | 3.41 | 1.59319 / 67.87 | element 7 |
| 12 | -452.202 | 0.1 | air |  |
| 13 | 51.5441 | 2.53 | 1.6968 / 55.48 | element 8 |
| 14 | 171.456 | d14 | air |  |
| 15 | infinity | 1.4 | air | stop |
| 16 | -348.825 | 1.29 | 1.72825 / 28.38 | element 9 |
| 17 | 41.809 | 2.16 | air |  |
| 18 | 74.9298 | 1.19 | 1.85 / 27.03 | element 10 |
| 19 | 38.2117 | 3.23 | 1.5168 / 63.8 | element 11 |
| 20 | -543.588 | 0.28 | air |  |
| 21 | 71.1546 | 2.16 | 1.90265 / 35.72 | element 12 |
| 22 | 311.075 | d22 | air |  |
| 23 | 70.6244 | 1.79 | 1.755 / 52.36 | element 13 |
| 24 | 2710.11 | d24 | air |  |
| 25 | 121.18 | 1.99 | 1.84666 / 23.8 | element 14 |
| 26 | -85.4601 | 0.79 | 1.7725 / 49.61 | element 15 |
| 27 | 27.6526 | d27 | air |  |
| 28 | 34.0186 | 0.99 | 1.90265 / 35.72 | element 16 |
| 29 | 25.5061 | 8.47 | 1.5168 / 63.8 | element 17 |
| 30 | -36.1299 | 2 | air |  |
| 31 | -54.7648 | 1.7 | 1.72916 / 54.62 | element 18 |
| 32 | -1228.74 | d32 | air |  |
| 33 | -37.2066 | 1.49 | 1.804 / 46.58 | element 19 |
| 34 | -150 | d34 | air |  |
| 35 | infinity | 2 | 1.5168 / 63.88 |  |
| 36 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.1546 | mm | 0.0446 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 123 | mm | 0.492 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 193.99 | mm | 0.776 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
