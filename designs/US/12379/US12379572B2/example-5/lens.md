# Telephoto lens, 15 elements, 291.01 mm, f/2.9

- lens: US12379572B2/example-5
- source: US12379572B2
- example: Example 5, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291.01
- f_number: 2.9
- half_field_deg: 5.16
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements with spherical surfaces only. The focal length is 291.01 mm at f/2.9, with a half
field of 5.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.96166 | 7.75 | 1.48749 / 70.44 | element 1 |
| 2 | infinity | 50 | air |  |
| 3 | 186.0849 | 6.75 | 1.48749 / 70.44 | element 2 |
| 4 | infinity | 37.5 | air |  |
| 5 | 87.89544 | 9.543 | 1.437 / 95.1 | element 3 |
| 6 | -397.86542 | 1.5 | 1.7495 / 35.33 | element 4 |
| 7 | 163.83028 | 9.79 | air |  |
| 8 | 38.48214 | 10.094 | 1.437 / 95.1 | element 5 |
| 9 | 98.66113 | 1.766 | 1.65412 / 39.68 | element 6 |
| 10 | 36.0802 | 9.732 | air |  |
| 11 | -214.44123 | 1.26 | 1.7888 / 28.43 | element 7 |
| 12 | 114.75999 | 4.152 | 1.92286 / 20.88 | element 8 |
| 13 | -501.26797 | 19.335 | air |  |
| 14 | 71.87029 | 4.427 | 1.48749 / 70.44 | element 9 |
| 15 | infinity | 2.741 | air |  |
| 16 | 127.41994 | 2.517 | 2.001 / 29.13 | element 10 |
| 17 | 653.97054 | 1.01 | 1.6727 / 32.17 | element 11 |
| 18 | 51.11743 | 5.221 | air |  |
| 19 | infinity | 16.244 | air | stop |
| 20 | 118.49525 | 4.328 | 1.84666 / 23.78 | element 12 |
| 21 | -42.25253 | 1.01 | 1.83481 / 42.74 | element 13 |
| 22 | 61.76817 | 1.405 | air |  |
| 23 | 375.82846 | 1 | 1.98613 / 16.48 | element 14 |
| 24 | 87.45955 | 5.231 | air |  |
| 25 | 98.60823 | 3.097 | 1.90043 / 37.37 | element 15 |
| 26 | -256.54078 | 62.379 | air |  |
| 27 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 28 | infinity | 2.393 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291.01 | mm | 1.16 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 66.653 | mm | 0.267 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent. Something stays unclear, see below.
- Table 10 prints 2ω = 10.8° but Table 11 prints ω = 5.16°; the half field follows Table 11.
