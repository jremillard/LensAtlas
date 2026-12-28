# Zoom lens, 23 elements, 154.326 to 582.562 mm, f/5.15 to 6.49

- lens: US10432870B2/table-6
- source: US10432870B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 154.326 to 582.562
- f_number: 5.15 to 6.49
- half_field_deg: 7.95 to 2.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 154.326 to 582.562 mm at f/5.15 to 6.49,
with a half field of 7.95 to 2.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 154.326 | 5.15 | 7.949 | 3.468 | 74.585 | 20.198 | 2.152 | 35.565 |
| 2 | 299.822 | 5.82 | 4.073 | 90.719 | 28.43 | 6.247 | 15.808 | 21.908 |
| 3 | 582.562 | 6.489 | 2.084 | 153.164 | 1 | 10.025 | 4.234 | 33.483 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 256.5497 | 3 | 1.80611 / 40.73 | element 1 |
| 2 | 124.5062 | 8.94 | 1.497 / 81.61 | element 2 |
| 3 | 783.4998 | 0.3 | air |  |
| 4 | 144.4673 | 9.355 | 1.497 / 81.61 | element 3 |
| 5 | -2668.046 | d5 | air |  |
| 6 | -261.2284 | 2 | 1.72916 / 54.67 | element 4 |
| 7 | 102.7619 | 4.067 | air |  |
| 8 | -81.6283 | 2 | 1.72916 / 54.67 | element 5 |
| 9 | 161.8564 | 3.979 | 1.84666 / 23.78 | element 6 |
| 10 | -217.0615 | d10 | air |  |
| 11 | 213.6568 | 7.24 | 1.59282 / 68.62 | element 7 |
| 12 | -103.7383 | 0.3 | air |  |
| 13 | 191.5233 | 4.516 | 1.497 / 81.61 | element 8 |
| 14 | -500 | 0.3 | air |  |
| 15 | 63.934 | 9.533 | 1.497 / 81.61 | element 9 |
| 16 | -125.6879 | 1.8 | 1.90366 / 31.31 | element 10 |
| 17 | 341.1838 | d17 | air |  |
| 18 | 68.7163 | 1.5 | 1.84666 / 23.78 | element 11 |
| 19 | 37.7184 | 6.375 | 1.62004 / 36.3 | element 12 |
| 20 | 8924.3686 | 2.017 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | -822.1021 | 3.62 | 1.84666 / 23.78 | element 13 |
| 23 | -67.5322 | 1 | 1.744 / 44.9 | element 14 |
| 24 | 55.2443 | d24 | air |  |
| 25 | -120.9184 | 1 | 1.92286 / 20.88 | element 15 |
| 26 | 52.9129 | 3.872 | 1.64769 / 33.84 | element 16 |
| 27 | -33.6359 | 1.006 | air |  |
| 28 | -260.4458 | 3.114 | 1.72825 / 28.32 | element 17 |
| 29 | -31.1805 | 1 | 1.72916 / 54.67 | element 18 |
| 30 | 35.2348 | 1.937 | air |  |
| 31 | 37.1706 | 5.389 | 1.62004 / 36.3 | element 19 |
| 32 | -21.3502 | 1 | 1.8919 / 37.13 | element 20 |
| 33 | 49.3011 | 0.3 | air |  |
| 34 | 34.1759 | 3.514 | 1.62004 / 36.3 | element 21 |
| 35 | 927.5071 | 22.839 | air |  |
| 36 | 42.0618 | 5.075 | 1.62004 / 36.3 | element 22 |
| 37 | -614.7783 | 13.959 | air |  |
| 38 | -37.4789 | 1.5 | 1.95375 / 32.32 | element 23 |
| 39 | -208.7708 | 24.035 | air |  |
| 40 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 41 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 154.326 | mm | 0.617 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 7.949 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 299.822 | mm | 1.2 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.073 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 582.562 | mm | 2.33 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.084 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
