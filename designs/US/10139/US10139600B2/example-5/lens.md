# Camera lens, 15 elements, 109.94 mm, f/2.07

- lens: US10139600B2/example-5
- source: US10139600B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 109.94
- f_number: 2.07
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements with spherical surfaces only. The focal length is 109.94 mm at f/2.07, with a half field
of 14.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.8923 | 3.45 | 1.95375 / 32.32 | element 1 |
| 2 | 265.6927 | 0.1 | air |  |
| 3 | 90.8382 | 5.9804 | 1.59282 / 68.62 | element 2 |
| 4 | -543.6406 | 0.2822 | air |  |
| 5 | infinity | 1.8501 | 1.51742 / 52.43 | element 3 |
| 6 | 53.3507 | 5.98 | 1.883 / 39.22 | element 4 |
| 7 | 204.648 | 1.4219 | air |  |
| 8 | infinity | 1.7715 | 1.6398 / 34.49 | element 5 |
| 9 | 31.6829 | 10.4552 | 1.55032 / 75.5 | element 6 |
| 10 | infinity | 5.9804 | air |  |
| 11 | infinity | 4.4967 | air | stop |
| 12 | -297.714 | 3.2827 | 2.1042 / 17.02 | element 7 |
| 13 | -81.2978 | 1.2291 | 1.883 / 39.22 | element 8 |
| 14 | 50.0806 | 17.4796 | air |  |
| 15 | -184.4306 | 3.2308 | 1.55032 / 75.5 | element 9 |
| 16 | -55.0988 | 1.5319 | 1.68893 / 31.16 | element 10 |
| 17 | -102.22 | 0.1 | air |  |
| 18 | 51.2965 | 8.7496 | 1.59282 / 68.62 | element 11 |
| 19 | -65.7152 | 1.8397 | 1.76182 / 26.61 | element 12 |
| 20 | 83.9313 | 12.9513 | air |  |
| 21 | 115.5111 | 7.0859 | 1.95375 / 32.32 | element 13 |
| 22 | -93.5426 | 21.1712 | air |  |
| 23 | -41.0671 | 1.5636 | 1.48749 / 70.24 | element 14 |
| 24 | -1241.5142 | 0.92 | air |  |
| 25 | 1931.9069 | 2.9896 | 1.883 / 39.22 | element 15 |
| 26 | -413.8329 | 19.8351 | air |  |
| 27 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 28 | infinity | 1.0148 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 109.94 | mm | 0.44 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.96 | mm | 0.0918 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
