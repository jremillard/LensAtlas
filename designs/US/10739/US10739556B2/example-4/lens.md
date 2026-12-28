# Telephoto lens, 16 elements, 242.541 mm, f/4.12

- lens: US10739556B2/example-4
- source: US10739556B2
- example: Example 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 242.541
- f_number: 4.12
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 16 elements with spherical surfaces only. The focal length is 242.541 mm at f/4.12, with a half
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
| 1 | 438.62055 | 4.341 | 1.48749 / 70.24 | element 1 |
| 2 | -438.62055 | 0.304 | air |  |
| 3 | 89.79334 | 9.252 | 1.497 / 81.54 | element 2 |
| 4 | -293.78721 | 1.868 | 1.6516 / 58.62 | element 3 |
| 5 | 178.26171 | 1.572 | air |  |
| 6 | 51.77411 | 2.111 | 1.51742 / 52.43 | element 4 |
| 7 | 35.69169 | 10.419 | 1.497 / 81.54 | element 5 |
| 8 | 100.73818 | 10.783 | air |  |
| 9 | 60.82735 | 4.246 | 1.90366 / 31.31 | element 6 |
| 10 | 133.7691 | 1.965 | 1.8061 / 40.93 | element 7 |
| 11 | 35.49136 | 15.648 | air |  |
| 12 | 41.87137 | 1.27 | 1.60562 / 43.71 | element 8 |
| 13 | 27.99728 | 7.655 | 1.497 / 81.54 | element 9 |
| 14 | 381.56007 | 9.769 | air |  |
| 15 | infinity | 3.471 | air | stop |
| 16 | 325.43949 | 1.012 | 1.8515 / 40.78 | element 10 |
| 17 | 50.38386 | 2.859 | air |  |
| 18 | -78.67246 | 0.884 | 1.72916 / 54.09 | element 11 |
| 19 | 33.78564 | 3.389 | 1.84666 / 23.78 | element 12 |
| 20 | 108.44583 | 7.422 | air |  |
| 21 | 126.22095 | 2.663 | 1.89286 / 20.36 | element 13 |
| 22 | 46.76052 | 7.711 | 1.67003 / 47.2 | element 14 |
| 23 | -114.04463 | 19.812 | air |  |
| 24 | 128.10953 | 5.096 | 1.60342 / 38.03 | element 15 |
| 25 | -93.31371 | 15.69 | air |  |
| 26 | -109.12859 | 1.72 | 1.72916 / 54.68 | element 16 |
| 27 | -794.71155 | 68.816 | air |  |
| 28 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.021 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 242.541 | mm | 0.97 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 70.948 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
