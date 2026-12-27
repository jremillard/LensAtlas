# Zoom lens, 23 elements, 25 to 65 mm, f/2.6

- lens: US9588323B2/example-5
- source: US9588323B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25 to 65
- f_number: 2.6
- half_field_deg: 31.88 to 13.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 23 elements with spherical surfaces only. The focal length is 25 to 65 mm at
f/2.6, with a half field of 31.88 to 13.45 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 30 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d17 | d24 | d29 |
|---|---|---|---|---|---|---|
| 1 | 25 | 2.6 | 31.88 | 2 | 23.15 | 9 |
| 2 | 65 | 2.6 | 13.45 | 28.4 | 1.5 | 4.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.355 | 2.1 | 1.7725 / 49.6 | element 1 |
| 2 | 41.229 | 12.23 | air |  |
| 3 | -380.228 | 2 | 1.58913 / 61.1 | element 2 |
| 4 | 98.397 | 7.84 | air |  |
| 5 | -92.869 | 2 | 1.58913 / 61.1 | element 3 |
| 6 | -316.725 | 2.5 | air |  |
| 7 | 105.425 | 5.55 | 1.80518 / 25.4 | element 4 |
| 8 | 825.973 | 1.72 | air |  |
| 9 | 160.201 | 9.38 | 1.497 / 81.5 | element 5 |
| 10 | -97.051 | 10.36 | air |  |
| 11 | 161.984 | 2 | 1.80518 / 25.4 | element 6 |
| 12 | 47.482 | 9.7 | 1.497 / 81.5 | element 7 |
| 13 | 969.234 | 0.15 | air |  |
| 14 | 86.414 | 9.28 | 1.48749 / 70.2 | element 8 |
| 15 | -126.274 | 0.15 | air |  |
| 16 | 64.28 | 5.18 | 1.72916 / 54.7 | element 9 |
| 17 | 214.49 | d17 | air |  |
| 18 | 154.05 | 1.15 | 1.7725 / 49.6 | element 10 |
| 19 | 25.902 | 4.65 | air |  |
| 20 | -76.39 | 1.08 | 1.58913 / 61.1 | element 11 |
| 21 | 29.222 | 3.46 | 1.84666 / 23.8 | element 12 |
| 22 | 233.703 | 3.4 | air |  |
| 23 | -27.396 | 1 | 1.58913 / 61.1 | element 13 |
| 24 | -58.095 | d24 | air |  |
| 25 | -143.825 | 3.02 | 1.58913 / 61.1 | element 14 |
| 26 | -52.506 | 0.1 | air |  |
| 27 | 70.738 | 5.75 | 1.497 / 81.5 | element 15 |
| 28 | -35.435 | 1.08 | 1.834 / 37.2 | element 16 |
| 29 | -82.654 | d29 | air |  |
| 30 | infinity | 5.95 | air | stop |
| 31 | 27.697 | 2 | 1.80518 / 25.4 | element 17 |
| 32 | 21.684 | 4.2 | 1.7725 / 49.6 | element 18 |
| 33 | 44.777 | 7.29 | air |  |
| 34 | 232.449 | 4.34 | 1.84666 / 23.8 | element 19 |
| 35 | -30.181 | 1.04 | 1.72047 / 34.7 | element 20 |
| 36 | 31.827 | 10 | air |  |
| 37 | 52.921 | 9.61 | 1.497 / 81.5 | element 21 |
| 38 | -18.447 | 1.04 | 1.84666 / 23.8 | element 22 |
| 39 | -57.128 | 0.2 | air |  |
| 40 | 76.756 | 3.87 | 1.80809 / 22.8 | element 23 |
| 41 | -306.05 | 43.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.99 | mm | 0.176 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.99 | mm | 0.176 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
