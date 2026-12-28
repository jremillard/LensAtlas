# Camera lens, 23 elements, 16.255 mm, f/2.81

- lens: US10444479B2/example-2
- source: US10444479B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.255
- f_number: 2.81
- half_field_deg: 43.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 16.255 mm at f/2.81, with a half field of
43.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.95708 | 2.319 | 1.91082 / 35.25 | element 1 |
| 2 | 33.55713 | 12.8 | air |  |
| 3 | -486.89275 | 2.201 | 1.90088 / 36.35 | element 2 |
| 4 | 59.29143 | 17.337 | air |  |
| 5 | 60.19182 | 4.001 | 1.89286 / 20.36 | element 3 |
| 6 | 84.04152 | 7.174 | air |  |
| 7 | 2669.1811 | 5.501 | 1.50116 / 80.85 | element 4 |
| 8 | -117.64746 | 4.456 | air |  |
| 9 | 260.41398 | 2.199 | 1.66972 / 32.28 | element 5 |
| 10 | 41.88532 | 13.12 | 1.48271 / 85.8 | element 6 |
| 11 | -83.33327 | 0.12 | air |  |
| 12 | 88.76264 | 4.338 | 1.70656 / 56.96 | element 7 |
| 13 | -422.69332 | 1.007 | air |  |
| 14 | 89.71789 | 3.628 | 1.57297 / 71.3 | element 8 |
| 15 | -167.16375 | 1.009 | air |  |
| 16 | 57.26885 | 1.2 | 1.90968 / 36.99 | element 9 |
| 17 | 27.32247 | 6.291 | air |  |
| 18 | -44.4446 | 1.201 | 1.43875 / 94.66 | element 10 |
| 19 | 32.89684 | 3.418 | air |  |
| 20 | 36.39245 | 5.61 | 1.5927 / 35.31 | element 11 |
| 21 | -35.99958 | 1.057 | 1.59282 / 68.62 | element 12 |
| 22 | 480.49877 | 19.711 | air |  |
| 23 | -27.76711 | 1.054 | 1.59282 / 68.62 | element 13 |
| 24 | -178.93785 | 2.114 | 1.5927 / 35.31 | element 14 |
| 25 | -122.06869 | 20.31 | air |  |
| 26 | infinity | 1.405 | air | stop |
| 27 | 133.74757 | 3.001 | 1.84667 / 23.83 | element 15 |
| 28 | -89.86159 | 0.428 | air |  |
| 29 | 34.0552 | 7.712 | 1.497 / 81.54 | element 16 |
| 30 | -31.5754 | 1.101 | 1.95283 / 32.41 | element 17 |
| 31 | 863.74902 | 9.513 | air |  |
| 32 | 107.44231 | 4.201 | 1.74964 / 35.28 | element 18 |
| 33 | -50.99343 | 1.095 | air |  |
| 34 | 43.40691 | 1.363 | 1.95199 / 32.51 | element 19 |
| 35 | 18.24527 | 5.52 | 1.72065 / 56.21 | element 20 |
| 36 | 119.45431 | 2.301 | air |  |
| 37 | 36.10682 | 10.929 | 1.43875 / 94.66 | element 21 |
| 38 | -23.70138 | 1.006 | 2.001 / 29.13 | element 22 |
| 39 | 24.93874 | 8.891 | air |  |
| 40 | 35.37002 | 5.603 | 1.48212 / 64.51 | element 23 |
| 41 | -50.49723 | 0 | air |  |
| 42 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 43 | infinity | 20.265 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.255 | mm | 0.065 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
