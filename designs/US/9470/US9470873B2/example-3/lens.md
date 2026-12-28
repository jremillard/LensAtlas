# Camera lens, 15 elements, 1 mm, f/1.9

- lens: US9470873B2/example-3
- source: US9470873B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.35073 | 0.1767 | 1.83481 / 42.73 | element 1 |
| 2 | -50.48717 | 0.0069 | air |  |
| 3 | 1.57922 | 0.0759 | 1.497 / 81.54 | element 2 |
| 4 | 0.70842 | 0.3264 | air |  |
| 5 | -2.36526 | 0.0517 | 1.84661 / 23.78 | element 3 |
| 6 | 1.19743 | 0.2611 | air |  |
| 7 | -2.83837 | 0.2854 | 1.90366 / 31.32 | element 4 |
| 8 | -1.48586 | 0.1845 | air |  |
| 9 | 1.39654 | 0.2379 | 1.90366 / 31.32 | element 5 |
| 10 | 16.98863 | 0.154 | air |  |
| 11 | -6.2573 | 0.0517 | 1.54814 / 45.79 | element 6 |
| 12 | 1.98962 | 0.1222 | air |  |
| 13 | -1.2922 | 0.0666 | 1.90366 / 31.32 | element 7 |
| 14 | -3.82381 | 0.1108 | 1.497 / 81.54 | element 8 |
| 15 | -1.47044 | 0.0116 | air |  |
| 16 | -24.3882 | 0.0559 | 1.71299 / 53.87 | element 9 |
| 17 | -3.70142 | 0.0965 | 1.84661 / 23.78 | element 10 |
| 18 | -1.68493 | 0.0793 | air |  |
| 19 | infinity | 0.2448 | air | stop |
| 20 | 2.61375 | 0.0992 | 1.804 / 46.58 | element 11 |
| 21 | -10.39642 | 0.2038 | air |  |
| 22 | 16.96094 | 0.0414 | 1.62588 / 35.7 | element 12 |
| 23 | 1.07771 | 0.0673 | air |  |
| 24 | 2.93463 | 0.3345 | 1.497 / 81.54 | element 13 |
| 25 | -0.64905 | 0.0621 | 1.84661 / 23.78 | element 14 |
| 26 | -1.49397 | 0.3303 | air |  |
| 27 | 8.18307 | 0.2165 | 1.71299 / 53.87 | element 15 |
| 28 | -1.58976 | 0.862 | air |  |
| 29 | infinity | 0.0793 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.276 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
