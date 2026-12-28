# Telephoto lens, 16 elements, 242.543 mm, f/4.12

- lens: US10739556B2/example-5
- source: US10739556B2
- example: Example 5, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 242.543
- f_number: 4.12
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 16 elements with spherical surfaces only. The focal length is 242.543 mm at f/4.12, with a half
field of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 438.63112 | 4.341 | 1.48749 / 70.24 | element 1 |
| 2 | -438.63112 | 0.247 | air |  |
| 3 | 92.49952 | 9.151 | 1.497 / 81.54 | element 2 |
| 4 | -281.77308 | 1.944 | 1.6516 / 58.62 | element 3 |
| 5 | 199.52458 | 2.02 | air |  |
| 6 | 51.99674 | 2.104 | 1.51742 / 52.43 | element 4 |
| 7 | 35.05062 | 10.529 | 1.497 / 81.54 | element 5 |
| 8 | 100.42818 | 9.278 | air |  |
| 9 | 58.2823 | 4.403 | 1.90366 / 31.31 | element 6 |
| 10 | 128.78569 | 2.008 | 1.8061 / 40.93 | element 7 |
| 11 | 35.51925 | 16.124 | air |  |
| 12 | 40.13445 | 2.005 | 1.60562 / 43.71 | element 8 |
| 13 | 28.70635 | 7.324 | 1.43387 / 95.18 | element 9 |
| 14 | 438.63092 | 8.543 | air |  |
| 15 | infinity | 3.724 | air | stop |
| 16 | 357.14738 | 1.02 | 1.8515 / 40.78 | element 10 |
| 17 | 50.57626 | 3.094 | air |  |
| 18 | -79.4234 | 0.977 | 1.72916 / 54.09 | element 11 |
| 19 | 35.36718 | 3.249 | 1.84666 / 23.78 | element 12 |
| 20 | 110.50728 | 6.394 | air |  |
| 21 | 152.50777 | 2.635 | 1.89286 / 20.36 | element 13 |
| 22 | 48.23139 | 7.735 | 1.67003 / 47.2 | element 14 |
| 23 | -107.6679 | 19.429 | air |  |
| 24 | 117.69688 | 6.666 | 1.60342 / 38.03 | element 15 |
| 25 | -85.7764 | 16.518 | air |  |
| 26 | -108.12557 | 1.484 | 1.72916 / 54.68 | element 16 |
| 27 | -1000.01947 | 68.82 | air |  |
| 28 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.032 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 242.543 | mm | 0.97 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 70.964 | mm | 0.284 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
