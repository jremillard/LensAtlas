# Zoom lens, 21 elements, 35.5 to 98.5 mm, f/2.04

- lens: US7268955B2/example-4
- source: US7268955B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.5 to 98.5
- f_number: 2.04
- half_field_deg: 17.18 to 6.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imager using the same". It has
21 elements with spherical surfaces only. The focal length is 35.5 to 98.5 mm at f/2.04, with a half
field of 17.18 to 6.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 | d25 | d32 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.5 | 2.04 | 17.185 | 3.6 | 38.24231 | 1.83713 | 8.05722 | 40.08196 |
| 2 | 59.2 | 2.04 | 10.35 | 18.8028 | 17.07717 | 4.31757 | 5.57678 | 46.03889 |
| 3 | 98.5 | 2.04 | 6.225 | 34.98754 | 1.8 | 8.39435 | 1.5 | 45.11561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 294.7069 | 4.5 | 1.51633 / 64.14 | element 1 |
| 2 | 73.605 | 6.659 | air |  |
| 3 | 176.9569 | 7.2 | 1.60311 / 60.64 | element 2 |
| 4 | -1692.8812 | 12.15811 | air |  |
| 5 | 206.7398 | 8.2 | 1.6779 / 55.34 | element 3 |
| 6 | -150.6413 | 4 | 1.76182 / 26.52 | element 4 |
| 7 | 526.4049 | 0.2 | air |  |
| 8 | 70.0284 | 10.819 | 1.497 / 81.54 | element 5 |
| 9 | -247.369 | d9 | air |  |
| 10 | 365.846 | 2.4 | 1.51633 / 64.14 | element 6 |
| 11 | 33.5333 | 5.0899 | air |  |
| 12 | -483.2895 | 2.2 | 1.48749 / 70.23 | element 7 |
| 13 | 49.2289 | 6.4473 | 1.80518 / 25.42 | element 8 |
| 14 | -77.7269 | 0.7356 | air |  |
| 15 | -145.6193 | 2 | 1.713 / 53.87 | element 9 |
| 16 | 57.5197 | 5.8007 | air |  |
| 17 | -31.2654 | 5.1715 | 1.69895 / 30.13 | element 10 |
| 18 | -83.4383 | d18 | air |  |
| 19 | infinity | 2 | air | stop |
| 20 | 107.8266 | 4 | 1.72916 / 54.68 | element 11 |
| 21 | -163.6507 | 0.2 | air |  |
| 22 | 41.3947 | 8.5699 | 1.497 / 81.54 | element 12 |
| 23 | -56.3516 | 1.5494 | air |  |
| 24 | -51.7375 | 2.1 | 1.7495 / 35.28 | element 13 |
| 25 | -110.7758 | d25 | air |  |
| 26 | -126.408 | 1.9 | 1.62004 / 36.26 | element 14 |
| 27 | 55.6482 | 7.1386 | air |  |
| 28 | -25.213 | 2.1 | 1.62004 / 36.26 | element 15 |
| 29 | -162.4763 | 4.8 | 1.80518 / 25.42 | element 16 |
| 30 | -47.9498 | 0.2 | air |  |
| 31 | -805.7123 | 8.2176 | 1.43875 / 94.93 | element 17 |
| 32 | -34.9001 | d32 | air |  |
| 33 | 4053.4647 | 4.7033 | 1.497 / 81.54 | element 18 |
| 34 | -77.3059 | 0.2 | air |  |
| 35 | 129.5582 | 5.6286 | 1.497 / 81.54 | element 19 |
| 36 | -90.5978 | 3.4846 | air |  |
| 37 | -44.1072 | 2.5 | 1.7495 / 35.28 | element 20 |
| 38 | -814.7874 | 0.2 | air |  |
| 39 | 67.201 | 4.6 | 1.7432 / 49.34 | element 21 |
| 40 | infinity | d40 | air |  |
| 41 | infinity | 4.5 | 1.51633 / 64.14 |  |
| 42 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.5 | mm | 0.142 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 59.2 | mm | 0.237 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 98.5 | mm | 0.394 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
