# Telephoto lens, 16 elements, 242.544 mm, f/4.12

- lens: US10739556B2/example-2
- source: US10739556B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 242.544
- f_number: 4.12
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 16 elements with spherical surfaces only. The focal length is 242.544 mm at f/4.12, with a half
field of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 438.63112 | 4.34 | 1.48749 / 70.24 | element 1 |
| 2 | -438.63112 | 0.244 | air |  |
| 3 | 89.95142 | 9.222 | 1.497 / 81.54 | element 2 |
| 4 | -298.18291 | 1.922 | 1.6516 / 58.62 | element 3 |
| 5 | 189.06449 | 1.324 | air |  |
| 6 | 52.16875 | 2.092 | 1.51742 / 52.43 | element 4 |
| 7 | 35.05016 | 10.532 | 1.497 / 81.54 | element 5 |
| 8 | 100.55785 | 9.937 | air |  |
| 9 | 58.28024 | 4.408 | 1.90366 / 31.31 | element 6 |
| 10 | 129.32334 | 1.964 | 1.8061 / 40.93 | element 7 |
| 11 | 34.9722 | 16.562 | air |  |
| 12 | 41.53249 | 2.37 | 1.56732 / 42.82 | element 8 |
| 13 | 29.4647 | 0.046 | air |  |
| 14 | 29.48842 | 7.089 | 1.43875 / 94.66 | element 9 |
| 15 | 438.63098 | 8.547 | air |  |
| 16 | infinity | 3.627 | air | stop |
| 17 | 357.14221 | 1.016 | 1.8515 / 40.78 | element 10 |
| 18 | 51.12345 | 3.011 | air |  |
| 19 | -79.73545 | 0.952 | 1.72916 / 54.09 | element 11 |
| 20 | 35.01621 | 3.27 | 1.84666 / 23.78 | element 12 |
| 21 | 109.09694 | 6.35 | air |  |
| 22 | 133.17181 | 2.622 | 1.89286 / 20.36 | element 13 |
| 23 | 46.22734 | 7.821 | 1.67003 / 47.2 | element 14 |
| 24 | -109.33289 | 19.772 | air |  |
| 25 | 126.83421 | 5.393 | 1.60342 / 38.03 | element 15 |
| 26 | -83.30638 | 16.677 | air |  |
| 27 | -105.35018 | 1.84 | 1.72916 / 54.68 | element 16 |
| 28 | -1000.19429 | 68.826 | air |  |
| 29 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 30 | infinity | 0.029 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 242.544 | mm | 0.97 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 70.966 | mm | 0.284 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
