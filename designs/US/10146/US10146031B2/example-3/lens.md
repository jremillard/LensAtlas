# Zoom lens, 23 elements, 12.321 to 492.842 mm, f/3.62 to 4.61

- lens: US10146031B2/example-3
- source: US10146031B2
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.321 to 492.842
- f_number: 3.62 to 4.61
- half_field_deg: 20 to 0.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging device". It has 23
elements with spherical surfaces only. The focal length is 12.321 to 492.842 mm at f/3.62 to 4.61,
with a half field of 20 to 0.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d24 |
|---|---|---|---|---|---|---|
| 1 | 12.321 | 3.62 | 20 | 4.505 | 150.499 | 1.98 |
| 2 | 65.893 | 3.62 | 3.8 | 72.11 | 69.023 | 15.85 |
| 3 | 492.842 | 4.61 | 0.5 | 101.47 | 4.483 | 51.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.45206 | 5.323 | 1.5168 / 64.2 | element 1 |
| 2 | 79.58831 | 23.767 | 1.497 / 81.54 | element 2 |
| 3 | -537.92082 | 0.43 | air |  |
| 4 | 122.021 | 5.334 | 1.70154 / 41.24 | element 3 |
| 5 | 68.68959 | 18.714 | 1.497 / 81.54 | element 4 |
| 6 | 26368.39073 | 2.85 | air |  |
| 7 | -378.67973 | 5 | 1.7859 / 44.2 | element 5 |
| 8 | 2286.86426 | d8 | air |  |
| 9 | 962.03985 | 1.01 | 1.7432 / 49.34 | element 6 |
| 10 | 19.42413 | 6.448 | 1.80518 / 25.42 | element 7 |
| 11 | 47.93096 | 3.028 | air |  |
| 12 | -219.91624 | 1.2 | 1.7725 / 49.6 | element 8 |
| 13 | 49.09829 | 4.076 | air |  |
| 14 | -50.79197 | 3.123 | 1.80518 / 25.42 | element 9 |
| 15 | -28.20582 | 3.033 | 1.7725 / 49.6 | element 10 |
| 16 | -314.62397 | d16 | air |  |
| 17 | 71.68965 | 6.48 | 1.43875 / 94.66 | element 11 |
| 18 | -73.12048 | 0.1 | air |  |
| 19 | 78.99175 | 1.908 | 1.801 / 34.97 | element 12 |
| 20 | 36.4193 | 4.565 | 1.497 / 81.54 | element 13 |
| 21 | -138.49475 | 0.1 | air |  |
| 22 | 60.79088 | 4.412 | 1.497 / 81.54 | element 14 |
| 23 | -57.20449 | 1 | 1.6968 / 55.53 | element 15 |
| 24 | -417.98626 | d24 | air |  |
| 25 | infinity | 2.921 | air | stop |
| 26 | -42.61473 | 2.654 | 1.63139 / 59.93 | element 16 |
| 27 | 21.78008 | 7.395 | 1.673 / 38.15 | element 17 |
| 28 | 42.39932 | 14.257 | air |  |
| 29 | -1288.39688 | 4.367 | 1.51633 / 64.14 | element 18 |
| 30 | -30.4743 | 11.223 | air |  |
| 31 | 2213.99644 | 2.521 | 1.497 / 81.54 | element 19 |
| 32 | -111.15843 | 6.131 | air |  |
| 33 | -29.97297 | 4.465 | 1.497 / 81.54 | element 20 |
| 34 | -87.40361 | 6.997 | air |  |
| 35 | 38.41224 | 2.95 | 1.60342 / 38.03 | element 21 |
| 36 | -65.75061 | 0.166 | air |  |
| 37 | 38.64831 | 1 | 1.801 / 34.97 | element 22 |
| 38 | 14.27395 | 3.995 | 1.43875 / 94.66 | element 23 |
| 39 | 134.85299 | 15 | air |  |
| 40 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 41 | infinity | 12.79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.321 | mm | 0.0493 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 28.779 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 65.893 | mm | 0.264 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.779 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 492.842 | mm | 1.97 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 28.779 | mm | 0.246 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
