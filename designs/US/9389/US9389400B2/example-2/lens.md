# Camera lens, 23 elements, 51.492 mm, f/2.89

- lens: US9389400B2/example-2
- source: US9389400B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.492
- f_number: 2.89
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 51.492 mm at f/2.89, with a half field of
15.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.14684 | 2.312 | 1.90366 / 31.31 | element 1 |
| 2 | 71.34579 | 6.799 | 1.497 / 81.54 | element 2 |
| 3 | 4466.14983 | 0.262 | air |  |
| 4 | 82.9206 | 4.599 | 1.45562 / 91.31 | element 3 |
| 5 | 222.61947 | 0.209 | air |  |
| 6 | 72.46651 | 7.001 | 1.48749 / 70.24 | element 4 |
| 7 | 2229.87611 | 1.199 | air |  |
| 8 | 83.14047 | 6.305 | 1.64769 / 33.79 | element 5 |
| 9 | -54.99973 | 1.501 | 1.61772 / 49.81 | element 6 |
| 10 | 22.65737 | 6.228 | air |  |
| 11 | -129.4671 | 1.009 | 1.53775 / 74.7 | element 7 |
| 12 | 23.4144 | 5.501 | 1.84661 / 23.88 | element 8 |
| 13 | 90.28797 | 3.246 | air |  |
| 14 | -32.56444 | 0.999 | 1.91082 / 35.25 | element 9 |
| 15 | -754.10763 | 12.356 | air |  |
| 16 | -139.28102 | 3.1 | 1.91082 / 35.25 | element 10 |
| 17 | -37.20322 | 0.1 | air |  |
| 18 | 45.57357 | 5.511 | 1.48749 / 70.24 | element 11 |
| 19 | -45.00113 | 1.1 | 1.80518 / 25.42 | element 12 |
| 20 | 302.73331 | 31.802 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 29.00638 | 5.564 | 1.53775 / 74.7 | element 13 |
| 23 | -83.12098 | 0.182 | air |  |
| 24 | 28.22418 | 2.499 | 1.65412 / 39.68 | element 14 |
| 25 | 48.84185 | 1.9 | air |  |
| 26 | -76.98887 | 1.21 | 1.90366 / 31.31 | element 15 |
| 27 | 20.91613 | 7.501 | 1.53775 / 74.7 | element 16 |
| 28 | -71.39743 | 3.663 | air |  |
| 29 | 101.15891 | 4.706 | 1.80518 / 25.42 | element 17 |
| 30 | -24.63022 | 0.882 | 1.603 / 65.44 | element 18 |
| 31 | 26.11599 | 3.199 | air |  |
| 32 | -41.5953 | 0.899 | 1.801 / 34.97 | element 19 |
| 33 | 49.70954 | 2.255 | air |  |
| 34 | 43.72156 | 5.6 | 1.8 / 29.84 | element 20 |
| 35 | -36.00246 | 2.992 | air |  |
| 36 | 36.16338 | 5.708 | 1.48749 / 70.24 | element 21 |
| 37 | -25.22381 | 1.199 | 1.80518 / 25.42 | element 22 |
| 38 | -148.78795 | 4.102 | air |  |
| 39 | -27.60609 | 1.199 | 1.91082 / 35.25 | element 23 |
| 40 | -43.25152 | 23.562 | air |  |
| 41 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 42 | infinity | 1.997037 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.492 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
