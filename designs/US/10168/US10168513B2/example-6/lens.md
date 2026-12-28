# Camera lens, 21 elements, 18.656 mm, f/2.66

- lens: US10168513B2/example-6
- source: US10168513B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.656
- f_number: 2.66
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 21
elements with spherical surfaces only. The focal length is 18.656 mm at f/2.66, with a half field of
39.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.66549 | 2.299 | 1.91082 / 35.25 | element 1 |
| 2 | 34.00689 | 14.131 | air |  |
| 3 | -124.89531 | 2.2 | 1.9048 / 36.44 | element 2 |
| 4 | 111.74292 | 6.718 | air |  |
| 5 | 67.81472 | 3.648 | 1.85475 / 21.63 | element 3 |
| 6 | 106.68591 | 9.474 | air |  |
| 7 | -145.76618 | 5.398 | 1.59282 / 68.62 | element 4 |
| 8 | -83.81236 | 7.367 | air |  |
| 9 | 102.39892 | 2.2 | 1.82445 / 25.85 | element 5 |
| 10 | 50.91658 | 13.321 | 1.53775 / 74.7 | element 6 |
| 11 | -71.89671 | 0.12 | air |  |
| 12 | 67.67433 | 3.402 | 1.883 / 40.76 | element 7 |
| 13 | 138.90793 | 0.948 | air |  |
| 14 | 48.33546 | 4.174 | 1.59282 / 68.62 | element 8 |
| 15 | 239.11911 | 0.512 | air |  |
| 16 | 68.13696 | 1.2 | 1.9 / 28.7 | element 9 |
| 17 | 21.87709 | 5.82 | air |  |
| 18 | -51.44792 | 1.199 | 1.59282 / 68.62 | element 10 |
| 19 | 49.56987 | 0.429 | air |  |
| 20 | 36.0722 | 4.158 | 1.85209 / 23.99 | element 11 |
| 21 | -71.76114 | 1.688 | air |  |
| 22 | -37.24351 | 2 | 1.81198 / 47.92 | element 12 |
| 23 | 247.39993 | 30.9 | air |  |
| 24 | 77.47632 | 1.051 | 1.9 / 38 | element 13 |
| 25 | 27.83184 | 5.927 | 1.43875 / 94.66 | element 14 |
| 26 | -150.3756 | 0.15 | air |  |
| 27 | 40.7163 | 3.04 | 1.9 / 31.31 | element 15 |
| 28 | 132.44096 | 16.48 | air |  |
| 29 | infinity | 10 | air | stop |
| 30 | 63.96933 | 2.952 | 1.9 / 38 | element 16 |
| 31 | -549.55272 | 7.105 | air |  |
| 32 | 77.19422 | 1.682 | 1.74089 / 27.96 | element 17 |
| 33 | 21.83532 | 7.118 | 1.53775 / 74.7 | element 18 |
| 34 | -58.27739 | 0.12 | air |  |
| 35 | 42.96027 | 10.009 | 1.47376 / 87.6 | element 19 |
| 36 | -25.04039 | 1.2 | 1.95375 / 32.32 | element 20 |
| 37 | 43.3657 | 2.014 | air |  |
| 38 | 220.98577 | 2 | 1.9 / 22.58 | element 21 |
| 39 | -311.28328 | 0 | air |  |
| 40 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 41 | infinity | 27.093 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.656 | mm | 0.0746 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
