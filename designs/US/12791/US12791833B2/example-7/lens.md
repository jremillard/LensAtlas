# Camera lens, 12 elements, 8.32 mm, f/5.6

- lens: US12791833B2/example-7
- source: US12791833B2
- example: Example 7, TABLE-US-00016 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.32
- f_number: 5.6
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements with spherical surfaces only. The focal length is 8.32 mm at f/5.6, with a half field of
35.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.1049 | 1.5282 | 1.8 / 29.84 | element 1 |
| 2 | 5.0862 | 1.3486 | air |  |
| 3 | 14.2315 | 1.0216 | 1.8515 / 40.78 | element 2 |
| 4 | 5.332 | 1.3911 | air |  |
| 5 | -28.9136 | 1.0102 | 1.53172 / 48.84 | element 3 |
| 6 | 5.6532 | 3.8739 | 1.8919 / 37.13 | element 4 |
| 7 | -13.815 | 0.0999 | air |  |
| 8 | 14.7104 | 1.0726 | 1.54814 / 45.78 | element 5 |
| 9 | 3.8882 | 0.3796 | air |  |
| 10 | 5.4348 | 2.0933 | 1.8919 / 37.13 | element 6 |
| 11 | 12.0792 | 0.8291 | air |  |
| 12 | infinity | 0.5002 | air | stop |
| 13 | 25.1857 | 2.3148 | 1.755 / 52.32 | element 7 |
| 14 | -7.3626 | 0.2712 | air |  |
| 15 | -52.0177 | 0.9998 | 1.78472 / 25.68 | element 8 |
| 16 | 7.1312 | 1.3234 | air |  |
| 17 | 9.8296 | 5.26 | 1.43875 / 94.66 | element 9 |
| 18 | -4.8512 | 0.7502 | 1.89286 / 20.36 | element 10 |
| 19 | -8.6635 | 0.0998 | air |  |
| 20 | -21.2181 | 0.75 | 1.497 / 81.54 | element 11 |
| 21 | -56.4302 | 1.2573 | air |  |
| 22 | 27.4346 | 2.7409 | 1.92286 / 18.9 | element 12 |
| 23 | -31.4612 | 1 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.14 |  |
| 25 | infinity | 3.4756 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.32 | mm | 0.0333 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.14 | mm | 0.0206 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
