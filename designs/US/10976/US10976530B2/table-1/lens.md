# Zoom lens, 23 elements, 103 to 388.525 mm, f/4.22 to 6.6

- lens: US10976530B2/table-1
- source: US10976530B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388.525
- f_number: 4.22 to 6.6
- half_field_deg: 11.85 to 3.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 103 to 388.525 mm at f/4.22 to 6.6, with
a half field of 11.85 to 3.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 23 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d23 | d29 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.222 | 11.852 | 35.15 | 47.907 | 17.585 | 10.429 | 8.513 | 42 |
| 2 | 245.96 | 6.034 | 4.954 | 78.282 | 17.658 | 14.019 | 8.019 | 10.923 | 75.816 |
| 3 | 388.525 | 6.603 | 3.134 | 105.16 | 2.978 | 16.466 | 4.818 | 14.124 | 88.049 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 368.1314 | 2 | 1.834 / 37.34 | element 1 |
| 2 | 133.4489 | 0.02 | 1.56732 / 42.84 | element 2 |
| 3 | 133.4489 | 5.347 | 1.497 / 81.61 | element 3 |
| 4 | -1204.8193 | 0.25 | air |  |
| 5 | 142.1182 | 5.404 | 1.48749 / 70.44 | element 4 |
| 6 | -588.8881 | d6 | air |  |
| 7 | -364.0644 | 1.3 | 1.75859 / 40.71 | element 5 |
| 8 | 30.4459 | 0.01 | 1.56732 / 42.84 | element 6 |
| 9 | 30.4459 | 3.9 | 1.80518 / 25.46 | element 7 |
| 10 | 128.0739 | 2.585 | air |  |
| 11 | -85.3484 | 1.25 | 1.64813 / 59.1 | element 8 |
| 12 | 308.6179 | d12 | air |  |
| 13 | 67.3877 | 4.76 | 1.497 / 81.61 | element 9 |
| 14 | -67.3877 | 0.48 | air |  |
| 15 | 48.6976 | 5.58 | 1.48749 / 70.44 | element 10 |
| 16 | -54.6296 | 0.01 | 1.56732 / 42.84 | element 11 |
| 17 | -54.6296 | 1.205 | 1.91034 / 34.96 | element 12 |
| 18 | 2993.4569 | 12.49 | air |  |
| 19 | -236.832 | 1.01 | 1.64627 / 53.55 | element 13 |
| 20 | 26.0845 | 0.01 | 1.56732 / 42.84 | element 14 |
| 21 | 26.0845 | 2.92 | 1.8061 / 33.27 | element 15 |
| 22 | 54.7403 | 5 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | 82.4222 | 4.03 | 1.51457 / 58.39 | element 16 |
| 25 | -46.8823 | 0.4 | air |  |
| 26 | 45.2941 | 4.81 | 1.53299 / 67.41 | element 17 |
| 27 | -40.4851 | 0.01 | 1.56732 / 42.84 | element 18 |
| 28 | -40.4851 | 1.1 | 1.90222 / 35.1 | element 19 |
| 29 | -520.4612 | d29 | air |  |
| 30 | 89.922 | 1 | 1.77841 / 48.98 | element 20 |
| 31 | 31.4119 | d31 | air |  |
| 32 | -32.4576 | 1.11 | 1.49506 / 69.88 | element 21 |
| 33 | 39.7392 | 0.01 | 1.56732 / 42.84 | element 22 |
| 34 | 39.7392 | 4.04 | 1.65274 / 33.01 | element 23 |
| 35 | -182.1743 | d35 | air |  |
| 36 | infinity | 2 | 1.5168 / 64.2 |  |
| 37 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.852 deg, position 1 | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 245.96 | mm | 0.984 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.954 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 388.525 | mm | 1.55 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.134 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
