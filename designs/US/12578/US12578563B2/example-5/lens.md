# Zoom lens, 21 elements, 103 to 388 mm, f/4.72 to 5.83

- lens: US12578563B2/example-5
- source: US12578563B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388
- f_number: 4.72 to 5.83
- half_field_deg: 12 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 21 elements with spherical surfaces only. The
focal length is 103 to 388 mm at f/4.72 to 5.83, with a half field of 12 to 3.05 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d15 | d19 | d24 | d31 | d35 | d39 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.72 | 12 | 1.5 | 2.96781 | 45.17538 | 1.5 | 2.24588 | 2.45752 | 11.49365 | 31.59668 |
| 2 | 200 | 4.81 | 6.1 | 55.44587 | 20.63888 | 22.60012 | 7.15032 | 1.5 | 7.49567 | 4.20368 | 33.84837 |
| 3 | 388 | 5.83 | 3.05 | 84.89443 | 36.57284 | 1.5 | 1.5 | 12.31617 | 2.15559 | 11.07534 | 32.31708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.7547 | 7.1 | 1.48749 / 70.32 | element 1 |
| 2 | -2673.8763 | d2 | air |  |
| 3 | 54.3416 | 6.9 | 1.43385 / 95.23 | element 2 |
| 4 | 395.2695 | 0.2 | air |  |
| 5 | 254.9799 | 1.8 | 1.834 / 37.18 | element 3 |
| 6 | 43.7519 | 0.4 | air |  |
| 7 | 43.1697 | 8.3 | 1.43385 / 95.23 | element 4 |
| 8 | -1349.8686 | d8 | air |  |
| 9 | -103.4436 | 1.3 | 1.49782 / 82.57 | element 5 |
| 10 | 45.2178 | 3.581 | air |  |
| 11 | -607.4954 | 1.4 | 1.7725 / 49.62 | element 6 |
| 12 | 41.2183 | 4.653 | 2.0509 / 26.94 | element 7 |
| 13 | -2240.9221 | 2.123 | air |  |
| 14 | -96.4829 | 1.3 | 1.72916 / 54.61 | element 8 |
| 15 | 190.6832 | d15 | air |  |
| 16 | 73.4321 | 4.06 | 1.497 / 81.54 | element 9 |
| 17 | -1221.9977 | 0.2 | air |  |
| 18 | 55.1976 | 5.041 | 1.497 / 81.54 | element 10 |
| 19 | -504.0704 | d19 | air |  |
| 20 | 47.1382 | 3.732 | 1.49782 / 82.57 | element 11 |
| 21 | 128.8291 | 2.813 | air |  |
| 22 | -148.5282 | 1.4 | 1.48749 / 70.32 | element 12 |
| 23 | infinity | 3 | air |  |
| 24 | infinity | d24 | air | stop |
| 25 | 84.8184 | 1.3 | 2.00069 / 25.46 | element 13 |
| 26 | 34.6177 | 3.118 | air |  |
| 27 | 58.27 | 6.75 | 1.603 / 65.44 | element 14 |
| 28 | -34.7763 | 1.2 | 1.834 / 37.18 | element 15 |
| 29 | -82.9878 | 1 | air |  |
| 30 | 40.7807 | 2.934 | 1.738 / 32.33 | element 16 |
| 31 | 79.4208 | d31 | air |  |
| 32 | 94.9267 | 3.861 | 1.72825 / 28.38 | element 17 |
| 33 | -59.6113 | 0.724 | air |  |
| 34 | -60.2546 | 1.1 | 1.83481 / 42.73 | element 18 |
| 35 | 38.9513 | d35 | air |  |
| 36 | -97.7819 | 2.75 | 1.68893 / 31.16 | element 19 |
| 37 | -49.0112 | 9.017 | air |  |
| 38 | -38.4972 | 1.1 | 1.83481 / 42.73 | element 20 |
| 39 | -242.2994 | d39 | air |  |
| 40 | 94.7874 | 4.134 | 1.64769 / 33.72 | element 21 |
| 41 | 2526.6166 | 32.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.8 | mm | 0.131 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.8 | mm | 0.131 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.8 | mm | 0.194 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints a full field of 61.00 degrees for position 3. That is a misprint for 6.10
  degrees: 61 degrees is impossible at this focal length, and with 6.10 degrees the image height is
  the same as in the other positions.
