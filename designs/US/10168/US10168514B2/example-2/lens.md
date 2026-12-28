# Zoom lens, 22 elements, 19.16 to 72.24 mm, f/2.81

- lens: US10168514B2/example-2
- source: US10168514B2
- example: Example 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.16 to 72.24
- f_number: 2.81
- half_field_deg: 38.43 to 10.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 19.16 to 72.24 mm at f/2.81, with a half
field of 38.43 to 10.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d13 | d15 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 19.16 | 2.81 | 38.43 | 0.48 | 0.48 | 24.79 | 20.46 |
| 2 | 38.32 | 2.81 | 19.98 | 11.12 | 14.55 | 5.78 | 14.77 |
| 3 | 72.24 | 2.81 | 10.99 | 24.66 | 17.67 | 3.11 | 0.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.49843 | 2.29978 | 1.910823 / 35.25 | element 1 |
| 2 | 36.60593 | 11.93997 | air |  |
| 3 | -170.49497 | 2.2226 | 1.882997 / 40.76 | element 2 |
| 4 | 123.97991 | 11.10707 | air |  |
| 5 | 78.56359 | 4.60994 | 1.758931 / 24.77 | element 3 |
| 6 | 178.29774 | 7.33912 | air |  |
| 7 | 485.11502 | 6.97962 | 1.496999 / 81.54 | element 4 |
| 8 | -96.3807 | 3.93201 | air |  |
| 9 | 99.29681 | 2.20205 | 1.740528 / 29.75 | element 5 |
| 10 | 41.15376 | 14.42472 | 1.53775 / 74.7 | element 6 |
| 11 | -95.75688 | 0.12 | air |  |
| 12 | 91.65753 | 3.84686 | 1.836478 / 44.96 | element 7 |
| 13 | 498.10287 | d13 | air |  |
| 14 | 222.37466 | 2.00001 | 1.43875 / 94.66 | element 8 |
| 15 | -583.00409 | d15 | air |  |
| 16 | 70.44263 | 1.22561 | 1.911795 / 31.76 | element 9 |
| 17 | 27.5349 | 5.98172 | air |  |
| 18 | -40.31233 | 1.32642 | 1.496999 / 81.54 | element 10 |
| 19 | 35.38548 | 2.1198 | air |  |
| 20 | 39.75755 | 3.72341 | 1.682061 / 29.56 | element 11 |
| 21 | -146.86589 | d21 | air |  |
| 22 | -34.2053 | 1.16051 | 1.695602 / 59.05 | element 12 |
| 23 | 85.48479 | 2.05197 | 1.80519 / 25.47 | element 13 |
| 24 | -494.16216 | d24 | air |  |
| 25 | infinity | 1.39998 | air | stop |
| 26 | 196.89361 | 2.71797 | 1.902 / 25.26 | element 14 |
| 27 | -77.71574 | 0.4287 | air |  |
| 28 | 32.58302 | 7.66309 | 1.43875 / 94.66 | element 15 |
| 29 | -36.33941 | 1.15971 | 1.903658 / 31.31 | element 16 |
| 30 | 285.77887 | 12.84824 | air |  |
| 31 | -1547.82841 | 3.36648 | 1.80519 / 25.47 | element 17 |
| 32 | -47.18327 | 3.51424 | air |  |
| 33 | 39.27414 | 1.82321 | 1.85478 / 24.8 | element 18 |
| 34 | 19.07778 | 5.66929 | 1.695602 / 59.05 | element 19 |
| 35 | 86.42178 | 0.30167 | air |  |
| 36 | 38.85705 | 12.74904 | 1.496999 / 81.54 | element 20 |
| 37 | -29.08941 | 1.47973 | 2.001003 / 29.13 | element 21 |
| 38 | 29.63583 | 18.40185 | air |  |
| 39 | 40.01005 | 6.78196 | 1.531717 / 48.84 | element 22 |
| 40 | -80.05392 | 0 | air |  |
| 41 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 42 | infinity | 21.01382 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.16 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 38.32 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 72.24 | mm | 0.289 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
