# Telephoto lens, 15 elements, 290.926 mm, f/4.16

- lens: US12379572B2/example-2
- source: US12379572B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 290.926
- f_number: 4.16
- half_field_deg: 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements with spherical surfaces only. The focal length is 290.926 mm at f/4.16, with a half
field of 2.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.77 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 229.05819 | 3.94 | 1.48749 / 70.24 | element 1 |
| 2 | infinity | 50.039 | air |  |
| 3 | 157.28918 | 5.815 | 1.48749 / 70.44 | element 2 |
| 4 | infinity | 27.5 | air |  |
| 5 | 78.79379 | 6.303 | 1.43875 / 94.66 | element 3 |
| 6 | -664.3874 | 2.26 | 1.61293 / 36.96 | element 4 |
| 7 | 120.85248 | 10.931 | air |  |
| 8 | 36.23141 | 5.271 | 1.43875 / 94.94 | element 5 |
| 9 | 57.94102 | 1.51 | 1.64769 / 33.84 | element 6 |
| 10 | 34.42606 | 6.94 | air |  |
| 11 | -463.6725 | 1.26 | 1.7888 / 28.43 | element 7 |
| 12 | 91.34182 | 2.786 | 1.92286 / 20.88 | element 8 |
| 13 | 549.29784 | 17.492 | air |  |
| 14 | 79.13268 | 3.337 | 1.48749 / 70.44 | element 9 |
| 15 | infinity | 21.96 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | 207.43313 | 3.119 | 1.86966 / 20.02 | element 10 |
| 18 | -61.49828 | 1.01 | 1.54814 / 45.78 | element 11 |
| 19 | 35.4571 | 3.719 | air |  |
| 20 | -50.68199 | 0.8 | 1.834 / 37.21 | element 12 |
| 21 | 116.39442 | 3.308 | air |  |
| 22 | 85.3724 | 1 | 1.84666 / 23.78 | element 13 |
| 23 | 43.35052 | 3.792 | 1.56883 / 56.36 | element 14 |
| 24 | -62.16924 | 28.407 | air |  |
| 25 | 150.43571 | 2.413 | 1.61293 / 36.96 | element 15 |
| 26 | -178.50209 | 59.772 | air |  |
| 27 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 28 | infinity | 2.378 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 290.926 | mm | 1.16 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 64.029 | mm | 0.256 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent. Something stays unclear, see below.
- Table 4 prints 2ω = 6.2° but Table 11 prints ω = 2.77°; the half field follows Table 11.
