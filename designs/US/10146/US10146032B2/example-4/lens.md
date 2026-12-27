# Zoom lens, 21 elements, 18.67 to 55.07 mm, f/2.66 to 2.69

- lens: US10146032B2/example-4
- source: US10146032B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.67 to 55.07
- f_number: 2.66 to 2.69
- half_field_deg: 39.2 to 14.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 21
elements with spherical surfaces only. The focal length is 18.67 to 55.07 mm at f/2.66 to 2.69, with
a half field of 39.2 to 14.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d15 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 18.67 | 2.66 | 39.2 | 0.98 | 0.51 | 31.37 | 15.52 |
| 2 | 37.34 | 2.67 | 20.53 | 19.02 | 9.94 | 14.71 | 4.7 |
| 3 | 55.07 | 2.69 | 14.24 | 34.64 | 10.23 | 1.18 | 2.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.90124 | 2.29914 | 1.910823 / 35.25 | element 1 |
| 2 | 33.77683 | 14.18047 | air |  |
| 3 | -123.49399 | 2.2 | 1.910823 / 35.25 | element 2 |
| 4 | 109.22144 | 6.92541 | air |  |
| 5 | 68.34505 | 3.69958 | 1.887549 / 20.54 | element 3 |
| 6 | 109.3999 | 9.72622 | air |  |
| 7 | -143.69959 | 4.94474 | 1.592824 / 68.62 | element 4 |
| 8 | -83.64868 | 7.56237 | air |  |
| 9 | 102.2253 | 2.1991 | 1.831408 / 25.56 | element 5 |
| 10 | 50.57346 | 13.32096 | 1.53775 / 74.7 | element 6 |
| 11 | -72.18766 | 0.1191 | air |  |
| 12 | 66.86857 | 3.48851 | 1.882997 / 40.76 | element 7 |
| 13 | 140.69287 | d13 | air |  |
| 14 | 49.2716 | 4.14469 | 1.591906 / 68.75 | element 8 |
| 15 | 244.49775 | d15 | air |  |
| 16 | 66.10591 | 1.20004 | 1.899996 / 38 | element 9 |
| 17 | 21.52241 | 5.81314 | air |  |
| 18 | -50.64314 | 1.19913 | 1.592824 / 68.62 | element 10 |
| 19 | 48.62843 | 0.44273 | air |  |
| 20 | 35.75799 | 4.10171 | 1.9 / 28.97 | element 11 |
| 21 | -78.36956 | 1.77775 | air |  |
| 22 | -37.79989 | 2.00055 | 1.825373 / 46.55 | element 12 |
| 23 | 227.10414 | d23 | air |  |
| 24 | 69.33326 | 1.05061 | 1.903658 / 31.31 | element 13 |
| 25 | 27.03898 | 5.98164 | 1.43875 / 94.66 | element 14 |
| 26 | -156.72089 | 0.15 | air |  |
| 27 | 39.2445 | 3.04102 | 1.846669 / 23.83 | element 15 |
| 28 | 122.27784 | d28 | air |  |
| 29 | infinity | 10 | air | stop |
| 30 | 60.37973 | 3.05899 | 1.8515 / 40.78 | element 16 |
| 31 | -534.13118 | 6.04331 | air |  |
| 32 | 82.30479 | 1.0991 | 1.698947 / 30.13 | element 17 |
| 33 | 21.04331 | 7.37819 | 1.53775 / 74.7 | element 18 |
| 34 | -56.4067 | 0.12 | air |  |
| 35 | 39.87246 | 9.79328 | 1.43875 / 94.66 | element 19 |
| 36 | -26.18031 | 1.20003 | 1.953748 / 32.32 | element 20 |
| 37 | 38.73573 | 2.04078 | air |  |
| 38 | 136.05682 | 2.00022 | 1.846669 / 23.83 | element 21 |
| 39 | -298.83333 | 0 | air |  |
| 40 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 41 | infinity | 28.03316 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.67 | mm | 0.0747 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 37.34 | mm | 0.149 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 55.07 | mm | 0.22 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
