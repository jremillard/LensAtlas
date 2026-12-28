# Camera lens, 21 elements, 46.018 mm, f/2.75

- lens: US10274698B2/example-2
- source: US10274698B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.018
- f_number: 2.75
- half_field_deg: 17.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 21
elements with spherical surfaces only. The focal length is 46.018 mm at f/2.75, with a half field of
17.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 444.09255 | 2 | 1.48749 / 70.24 | element 1 |
| 2 | 52.74249 | 1.277 | air |  |
| 3 | 51.60553 | 4.074 | 1.84667 / 23.79 | element 2 |
| 4 | 82.16037 | 6.492 | air |  |
| 5 | -192.52874 | 2 | 1.83481 / 42.72 | element 3 |
| 6 | 164.76639 | 2.437 | air |  |
| 7 | 213.97971 | 6.245 | 1.497 / 81.54 | element 4 |
| 8 | -91.3481 | 8.821 | air |  |
| 9 | 79.05562 | 2.2 | 1.84667 / 23.79 | element 5 |
| 10 | 45.42169 | 8.968 | 1.43875 / 94.66 | element 6 |
| 11 | 3885.55273 | 0.121 | air |  |
| 12 | 56.53743 | 6.889 | 1.72916 / 54.68 | element 7 |
| 13 | 623.26062 | 11.064 | air |  |
| 14 | -236.74725 | 1.201 | 1.91082 / 35.25 | element 8 |
| 15 | 33.97322 | 4.547 | air |  |
| 16 | -32.31626 | 1.259 | 1.497 / 81.54 | element 9 |
| 17 | 49.03995 | 0.537 | air |  |
| 18 | 53.1699 | 3.803 | 1.89286 / 20.36 | element 10 |
| 19 | -223.44243 | 1.21 | 1.85478 / 24.8 | element 11 |
| 20 | -545.46043 | 24.681 | air |  |
| 21 | 188.34121 | 3.368 | 1.95375 / 32.32 | element 12 |
| 22 | -87.65364 | 0.2 | air |  |
| 23 | 124.41235 | 5.152 | 1.59282 / 68.62 | element 13 |
| 24 | -40.49428 | 1.2 | 1.78472 / 25.68 | element 14 |
| 25 | 2078.18432 | 13.393 | air |  |
| 26 | infinity | 3.704 | air | stop |
| 27 | 32.47074 | 10.709 | 1.43875 / 94.66 | element 15 |
| 28 | -31.91695 | 1.201 | 1.734 / 51.47 | element 16 |
| 29 | 152.33524 | 3.659 | air |  |
| 30 | 229.76082 | 4.671 | 1.6668 / 33.05 | element 17 |
| 31 | -42.20381 | 1.625 | air |  |
| 32 | 31.9431 | 5.743 | 1.603 / 65.44 | element 18 |
| 33 | -109.17735 | 1.2 | 1.91082 / 35.25 | element 19 |
| 34 | 26.09253 | 7.246 | air |  |
| 35 | 45.09147 | 2.586 | 1.90366 / 31.31 | element 20 |
| 36 | 111.38681 | 4.689 | air |  |
| 37 | -22.26014 | 1.201 | 1.48749 / 70.24 | element 21 |
| 38 | -30.51955 | 5 | air |  |
| 39 | infinity | 2 | 1.51633 / 64.14 |  |
| 40 | infinity | 28.387 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.018 | mm | 0.184 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
