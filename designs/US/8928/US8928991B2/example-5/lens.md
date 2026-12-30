# Zoom lens, 21 elements, 30 to 150 mm, f/4

- lens: US8928991B2/example-5
- source: US8928991B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 150
- f_number: 4
- half_field_deg: 27.4 to 5.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 21 elements and one aspheric surface. The focal length is 30 to 150 mm
at f/4, with a half field of 27.4 to 5.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 27 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d21 | d26 |
|---|---|---|---|---|---|---|
| 1 | 30 | 4 | 27.4 | 1.5 | 38.25 | 20 |
| 2 | 70 | 4 | 12.52 | 32.58 | 25.71 | 1.47 |
| 3 | 150 | 4 | 5.92 | 44.16 | 1.5 | 14.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 295.01268 | 2.66 | 1.772499 / 49.6 | element 1 |
| 2 | 57.20621 | 16.51744 | air |  |
| 3 | -126.03429 | 2.375 | 1.58913 / 61.14 | element 2 |
| 4 | -752.89141 | 1.04955 | air |  |
| 5 | 92.29299 | 4.75 | 1.92286 / 18.9 | element 3 |
| 6 | 155.58877 | 3.80686 | air |  |
| 7 | 344.35398 | 2.28 | 1.805181 / 25.42 | element 4 |
| 8 | 126.07007 | 14.08461 | 1.58913 / 61.14 | element 5 |
| 9 | -116.07149 | 18.59321 | air |  |
| 10 | 99.01089 | 2.185 | 1.805181 / 25.42 | element 6 |
| 11 | 55.58844 | 16.67748 | 1.496999 / 81.54 | element 7 |
| 12 | -195.44112 | 0.19 | air |  |
| 13 | 66.75712 | 8.88535 | 1.59522 / 67.74 | element 8 |
| 14 | 752.8962 | d14 | air |  |
| 15 | 98.72346 | 1.235 | 1.816 / 46.62 | element 9 |
| 16 | 30.28261 | 4.84874 | air |  |
| 17 | -55.04852 | 1.14 | 1.58913 / 61.14 | element 10 |
| 18 | 29.02742 | 4.45572 | 1.808095 / 22.76 | element 11 |
| 19 | 683.54291 | 1.82601 | air |  |
| 20 | -43.07889 | 1.235 | 1.772499 / 49.6 | element 12 |
| 21 | 1337.7363 | d21 | air | asphere |
| 22 | 66.18922 | 1.235 | 1.834 / 37.16 | element 13 |
| 23 | 34.65998 | 3.06641 | 1.48749 / 70.23 | element 14 |
| 24 | -157.47489 | 0.19 | air |  |
| 25 | 90.68628 | 1.90796 | 1.58913 / 61.14 | element 15 |
| 26 | -244.91474 | d26 | air |  |
| 27 | infinity | 1.49938 | air | stop |
| 28 | 31.00767 | 1.425 | 1.755199 / 27.51 | element 16 |
| 29 | 19.78262 | 3.46411 | 1.59201 / 67.02 | element 17 |
| 30 | 83.92386 | 14.71759 | air |  |
| 31 | 48.39285 | 3.81455 | 1.761821 / 26.52 | element 18 |
| 32 | -23.3822 | 1.2 | 1.749505 / 35.33 | element 19 |
| 33 | 24.14287 | 15.00026 | air |  |
| 34 | 37.69649 | 7.47218 | 1.496999 / 81.54 | element 20 |
| 35 | -31.38922 | 4.19375 | air |  |
| 36 | -28.03877 | 1.2 | 1.90366 / 31.32 | element 21 |
| 37 | -56.90913 | 46.04769 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 6475.21 | 7.28288E-07 | 1.43818E-09 | -1.89454E-11 | -7.91776E-14 | 9.52326E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.05 | mm | 0.184 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.05 | mm | 0.184 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.05 | mm | 0.184 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
