# Camera lens, 23 elements, 51.153 mm, f/2.89

- lens: US9389400B2/example-4
- source: US9389400B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.153
- f_number: 2.89
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 51.153 mm at f/2.89, with a half field of
15.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.1309 | 2.312 | 1.8061 / 33.27 | element 1 |
| 2 | 76.50883 | 7.2 | 1.497 / 81.54 | element 2 |
| 3 | -3204.67292 | 0.262 | air |  |
| 4 | 71.91851 | 6.2 | 1.43875 / 94.94 | element 3 |
| 5 | 718.81472 | 0.209 | air |  |
| 6 | 63.83157 | 5.5 | 1.43875 / 94.94 | element 4 |
| 7 | 286.1189 | 1.199 | air |  |
| 8 | 127.11673 | 5.51 | 1.72047 / 34.71 | element 5 |
| 9 | -52.90722 | 1.2 | 1.6223 / 53.17 | element 6 |
| 10 | 24.99227 | 6.501 | air |  |
| 11 | -273.4511 | 1.511 | 1.59522 / 67.74 | element 7 |
| 12 | 26.07897 | 5.501 | 1.84661 / 23.88 | element 8 |
| 13 | 90.43692 | 4 | air |  |
| 14 | -28.20939 | 1.001 | 1.883 / 40.76 | element 9 |
| 15 | -219.42843 | 17.079 | air |  |
| 16 | 4368.42118 | 3.099 | 1.91082 / 35.25 | element 10 |
| 17 | -45.70178 | 0.1 | air |  |
| 18 | 75.5367 | 5.511 | 1.497 / 81.54 | element 11 |
| 19 | -37.32451 | 1.1 | 1.80518 / 25.42 | element 12 |
| 20 | -582.894 | 28.994 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 31.57617 | 7.001 | 1.497 / 81.54 | element 13 |
| 23 | -84.25408 | 1.501 | air |  |
| 24 | 32.66369 | 2.5 | 1.65412 / 39.68 | element 14 |
| 25 | 452.11337 | 1.799 | air |  |
| 26 | -77.71874 | 1.21 | 1.90366 / 31.31 | element 15 |
| 27 | 23.15115 | 5.5 | 1.497 / 81.54 | element 16 |
| 28 | -93.31207 | 2.001 | air |  |
| 29 | 664.84163 | 4.161 | 1.80518 / 25.42 | element 17 |
| 30 | -28.96139 | 1.201 | 1.58313 / 59.37 | element 18 |
| 31 | 23.87736 | 3.2 | air |  |
| 32 | -37.84433 | 0.899 | 1.801 / 34.97 | element 19 |
| 33 | 66.37072 | 2.215 | air |  |
| 34 | 45.41616 | 8.001 | 1.80518 / 25.42 | element 20 |
| 35 | -36.36637 | 1.453 | air |  |
| 36 | 44.07982 | 7.31 | 1.48749 / 70.24 | element 21 |
| 37 | -23.31946 | 1.2 | 1.80518 / 25.42 | element 22 |
| 38 | -147.09849 | 2.999 | air |  |
| 39 | -27.43891 | 1.2 | 1.91082 / 35.25 | element 23 |
| 40 | -35.75126 | 22.213 | air |  |
| 41 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 42 | infinity | 2.000115 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.153 | mm | 0.205 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
