# Camera lens, 21 elements, 46.017 mm, f/2.75

- lens: US10274698B2/example-8
- source: US10274698B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.017
- f_number: 2.75
- half_field_deg: 17.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 21
elements with spherical surfaces only. The focal length is 46.017 mm at f/2.75, with a half field of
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
| 1 | 395.08456 | 2 | 1.5168 / 64.2 | element 1 |
| 2 | 52.44829 | 1.268 | air |  |
| 3 | 51.43821 | 4.112 | 1.84661 / 23.88 | element 2 |
| 4 | 84.3972 | 6.479 | air |  |
| 5 | -187.6137 | 2 | 1.83481 / 42.72 | element 3 |
| 6 | 168.80701 | 2.422 | air |  |
| 7 | 216.97549 | 6.221 | 1.497 / 81.54 | element 4 |
| 8 | -90.71817 | 8.728 | air |  |
| 9 | 77.46538 | 2.2 | 1.84667 / 23.79 | element 5 |
| 10 | 45.20239 | 8.952 | 1.43875 / 94.66 | element 6 |
| 11 | 2396.89319 | 0.121 | air |  |
| 12 | 56.91142 | 6.847 | 1.72916 / 54.68 | element 7 |
| 13 | 616.18294 | 11.112 | air |  |
| 14 | -234.30428 | 1.201 | 1.91082 / 35.25 | element 8 |
| 15 | 33.98105 | 4.549 | air |  |
| 16 | -32.43369 | 1.234 | 1.497 / 81.54 | element 9 |
| 17 | 48.47752 | 0.536 | air |  |
| 18 | 52.65976 | 3.798 | 1.89286 / 20.36 | element 10 |
| 19 | -287.80793 | 1.21 | 1.85478 / 24.8 | element 11 |
| 20 | -526.1638 | 24.682 | air |  |
| 21 | 195.84851 | 3.374 | 1.95375 / 32.32 | element 12 |
| 22 | -88.73565 | 0.2 | air |  |
| 23 | 123.00977 | 5.157 | 1.59282 / 68.62 | element 13 |
| 24 | -40.94393 | 1.2 | 1.78472 / 25.68 | element 14 |
| 25 | 2424.86514 | 13.468 | air |  |
| 26 | infinity | 3.704 | air | stop |
| 27 | 32.52003 | 10.733 | 1.43875 / 94.66 | element 15 |
| 28 | -32.4225 | 1.201 | 1.734 / 51.47 | element 16 |
| 29 | 162.54442 | 3.665 | air |  |
| 30 | 208.51898 | 4.669 | 1.6668 / 33.05 | element 17 |
| 31 | -43.30024 | 1.613 | air |  |
| 32 | 31.87117 | 5.745 | 1.603 / 65.44 | element 18 |
| 33 | -109.55693 | 1.2 | 1.91082 / 35.25 | element 19 |
| 34 | 26.07226 | 7.292 | air |  |
| 35 | 45.56933 | 2.566 | 1.90366 / 31.31 | element 20 |
| 36 | 111.24945 | 4.697 | air |  |
| 37 | -22.03449 | 1.201 | 1.48749 / 70.24 | element 21 |
| 38 | -30.32928 | 5 | air |  |
| 39 | infinity | 2 | 1.51633 / 64.14 |  |
| 40 | infinity | 28.38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.017 | mm | 0.184 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
