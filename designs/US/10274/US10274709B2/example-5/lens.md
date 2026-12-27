# Camera lens, 13 elements, 118.992 mm, f/4.12

- lens: US10274709B2/example-5
- source: US10274709B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 118.992
- f_number: 4.12
- half_field_deg: 13.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 118.992 mm at f/4.12, with a half
field of 13.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.82662 | 5.027 | 1.48749 / 70.24 | element 1 |
| 2 | -1077.13764 | 0.15 | air |  |
| 3 | 42.44558 | 6.639 | 1.497 / 81.54 | element 2 |
| 4 | -3289.30984 | 1.5 | 1.62588 / 35.7 | element 3 |
| 5 | 33.46589 | 1.278 | air |  |
| 6 | 45.83183 | 4.074 | 1.804 / 46.58 | element 4 |
| 7 | 230.75096 | 2.5 | air |  |
| 8 | -364.60488 | 1.5 | 1.72916 / 54.68 | element 5 |
| 9 | 38.05748 | 2.888 | air |  |
| 10 | -1344.0248 | 1.51 | 1.51742 / 52.43 | element 6 |
| 11 | 29.39772 | 3.906 | 1.80518 / 25.42 | element 7 |
| 12 | 72.94994 | 23.134 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 101.4981 | 6.01 | 1.59522 / 67.73 | element 8 |
| 15 | -36.29705 | 1.5 | 1.8044 / 39.59 | element 9 |
| 16 | -79.31653 | 26.445 | air |  |
| 17 | -222081.53762 | 5.875 | 1.497 / 81.54 | element 10 |
| 18 | -31.43658 | 1.5 | 1.72342 / 37.95 | element 11 |
| 19 | -47.71266 | 39.863 | air |  |
| 20 | -52.47865 | 1.51 | 1.618 / 63.33 | element 12 |
| 21 | 93.1142 | 4.031 | 1.801 / 34.97 | element 13 |
| 22 | -854.66935 | 28.954 | air |  |
| 23 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 24 | infinity | 1.076 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 118.992 | mm | 0.476 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.33796 | mm | 0.0595 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.07663). The patent means something else, or the number was misread.
