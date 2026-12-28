# Camera lens, 22 elements, 19.162 mm, f/2.81

- lens: US10444479B2/example-5
- source: US10444479B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.162
- f_number: 2.81
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 19.162 mm at f/2.81, with a half field of
38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.49843 | 2.3 | 1.91082 / 35.25 | element 1 |
| 2 | 36.60593 | 11.94 | air |  |
| 3 | -170.49497 | 2.223 | 1.883 / 40.76 | element 2 |
| 4 | 123.97991 | 11.107 | air |  |
| 5 | 78.56359 | 4.61 | 1.75893 / 24.77 | element 3 |
| 6 | 178.29774 | 7.339 | air |  |
| 7 | 485.11502 | 6.98 | 1.497 / 81.54 | element 4 |
| 8 | -96.3807 | 3.932 | air |  |
| 9 | 99.29681 | 2.202 | 1.74053 / 29.75 | element 5 |
| 10 | 41.15376 | 14.425 | 1.53775 / 74.7 | element 6 |
| 11 | -95.75688 | 0.12 | air |  |
| 12 | 91.65753 | 3.847 | 1.83648 / 44.96 | element 7 |
| 13 | 498.10287 | 0.485 | air |  |
| 14 | 222.37466 | 2 | 1.43875 / 94.66 | element 8 |
| 15 | -583.00409 | 0.475 | air |  |
| 16 | 70.44263 | 1.226 | 1.91179 / 31.76 | element 9 |
| 17 | 27.5349 | 5.982 | air |  |
| 18 | -40.31233 | 1.326 | 1.497 / 81.54 | element 10 |
| 19 | 35.38548 | 2.12 | air |  |
| 20 | 39.75755 | 3.723 | 1.68206 / 29.56 | element 11 |
| 21 | -146.86589 | 24.793 | air |  |
| 22 | -34.2053 | 1.161 | 1.6956 / 59.05 | element 12 |
| 23 | 85.48479 | 2.052 | 1.80519 / 25.48 | element 13 |
| 24 | -494.16216 | 20.463 | air |  |
| 25 | infinity | 1.4 | air | stop |
| 26 | 196.89361 | 2.718 | 1.902 / 25.26 | element 14 |
| 27 | -77.71574 | 0.429 | air |  |
| 28 | 32.58302 | 7.663 | 1.43875 / 94.66 | element 15 |
| 29 | -36.33941 | 1.16 | 1.90366 / 31.31 | element 16 |
| 30 | 285.77887 | 12.848 | air |  |
| 31 | -1547.82841 | 3.366 | 1.80519 / 25.48 | element 17 |
| 32 | -47.18327 | 3.514 | air |  |
| 33 | 39.27414 | 1.823 | 1.85478 / 24.8 | element 18 |
| 34 | 19.07778 | 5.669 | 1.6956 / 59.05 | element 19 |
| 35 | 86.42178 | 0.302 | air |  |
| 36 | 38.85705 | 12.749 | 1.497 / 81.54 | element 20 |
| 37 | -29.08941 | 1.48 | 2.001 / 29.13 | element 21 |
| 38 | 29.63583 | 18.402 | air |  |
| 39 | 40.01005 | 6.782 | 1.53172 / 48.84 | element 22 |
| 40 | -80.05392 | 0 | air |  |
| 41 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 42 | infinity | 21.014 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.162 | mm | 0.0766 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
