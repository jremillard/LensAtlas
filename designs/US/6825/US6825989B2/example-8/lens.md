# Zoom lens, 17 elements, 7.26 to 74.75 mm, f/2.8 to 3.5

- lens: US6825989B2/example-8
- source: US6825989B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.26 to 74.75
- f_number: 2.8 to 3.5
- half_field_deg: 38.43 to 4.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 17 elements and 3 aspheric
surfaces. The focal length is 7.26 to 74.75 mm at f/2.8 to 3.5, with a half field of 38.43 to 4.11
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d22 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.26 | 2.8 | 38.43 | 1.51813 | 43.62221 | 19.3497 | 2.58148 | 8.6749 | 4.28215 |
| 2 | 13.00004 | 3.2452 | not given | 10.76717 | 20.67892 | 13.11504 | 8.81614 | 7.4344 | 5.52265 |
| 3 | 23.3 | 3.5 | 13.04 | 29.8451 | 10.31138 | 9.54525 | 12.38593 | 5.56358 | 7.39346 |
| 4 | 41.7301 | 3.5 | not given | 47.35892 | 5.77694 | 5.96595 | 15.96522 | 5.04338 | 7.91366 |
| 5 | 74.75 | 3.5 | 4.11 | 58.73695 | 1.73681 | 0.99829 | 20.93289 | 5.18729 | 7.76975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.0084 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 85.1308 | 0.2 | air |  |
| 3 | 89.0506 | 6.8812 | 1.497 / 81.54 | element 2 |
| 4 | -500.664 | 0.2 | air |  |
| 5 | 71.0865 | 4.9871 | 1.6968 / 55.53 | element 3 |
| 6 | 321.2628 | d6 | air |  |
| 7 | -1661.3349 | 1.7 | 1.7725 / 49.6 | element 4 |
| 8 | 18.095 | 8.8337 | air |  |
| 9 | -62.2296 | 0.2 | 1.53508 / 40.94 | element 5, asphere |
| 10 | -129.5877 | 1.3 | 1.7725 / 49.6 | element 6 |
| 11 | 1178.5652 | 3.1344 | air |  |
| 12 | -33.4282 | 1.179 | 1.48749 / 70.23 | element 7 |
| 13 | 90.9167 | 4.3569 | 1.84666 / 23.78 | element 8 |
| 14 | -65.502 | d14 | air |  |
| 15 | infinity | 2.6661 | air | stop |
| 16 | -14.4489 | 0.9955 | 1.7725 / 49.6 | element 9 |
| 17 | -16.4057 | d17 | air |  |
| 18 | 29.3239 | 5.305 | 1.8061 / 40.74 | element 10, asphere |
| 19 | 422.7477 | 0.4857 | air |  |
| 20 | 93.3084 | 1.0357 | 1.69895 / 30.13 | element 11 |
| 21 | 16.2156 | 5.2656 | 1.497 / 81.54 | element 12 |
| 22 | -38.2018 | d22 | air |  |
| 23 | -65.0932 | 0.9 | 1.51633 / 64.14 | element 13 |
| 24 | 13.7958 | 2.9478 | 1.84666 / 23.78 | element 14 |
| 25 | 19.9898 | d25 | air |  |
| 26 | 26.7797 | 4.1503 | 1.497 / 81.54 | element 15, asphere |
| 27 | -33.3863 | 0.15 | air |  |
| 28 | 66.7328 | 4.3835 | 1.618 / 63.33 | element 16 |
| 29 | -18.3728 | 1 | 1.80518 / 25.42 | element 17 |
| 30 | -118.1096 | d30 | air |  |
| 31 | infinity | 16 | 1.51633 / 64.14 |  |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 1.7476E-05 | 1.7656E-08 | 2.5483E-11 |
| 18 | 0 | -7.2819E-06 | 1.549E-08 | -1.0251E-10 |
| 26 | 0 | -1.2862E-05 | -1.1215E-08 | 2.6887E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.26 | mm | 0.029 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 13.00004 | mm | 0.052 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | lens table of Example 8 in text.md |
| f_4 | focal length | position 4 | 41.7301 | mm | 0.167 | printed | lens table of Example 8 in text.md |
| f_5 | focal length | position 5 | 74.75 | mm | 0.299 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
