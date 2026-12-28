# Camera lens, 16 elements, 1 mm, f/1.9

- lens: US9261678B2/example-3
- source: US9261678B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus". It
has 16 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field
of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.138694 | 0.4391 | 1.7725 / 49.6 | element 1 |
| 2 | 10.378872 | 0.0167 | air |  |
| 3 | 2.370282 | 0.0834 | 1.618 / 63.33 | element 2 |
| 4 | 1.195041 | 0.5558 | air |  |
| 5 | 3.779666 | 0.0834 | 1.80809 / 22.76 | element 3 |
| 6 | 1.056083 | 0.4675 | air |  |
| 7 | 9.8319 | 0.0945 | 1.497 / 81.54 | element 4 |
| 8 | 2.093741 | 0.6148 | air |  |
| 9 | 27.791658 | 0.5558 | 1.8061 / 40.92 | element 5 |
| 10 | -0.995985 | 0.2112 | 1.71736 / 29.52 | element 6 |
| 11 | -11.978471 | 0.0167 | air |  |
| 12 | 9.186432 | 0.2446 | 1.84661 / 23.78 | element 7 |
| 13 | -4.986438 | 0.061 | air |  |
| 14 | -2.779166 | 0.0834 | 1.83481 / 42.73 | element 8 |
| 15 | 2.064869 | 0.3668 | 1.84139 / 24.56 | element 9 |
| 16 | -3.277541 | 0.3474 | air |  |
| 17 | infinity | 0.2373 | air | stop |
| 18 | 1.348934 | 0.1723 | 1.51633 / 64.14 | element 10 |
| 19 | 1.667469 | 0.3263 | air |  |
| 20 | 4.166249 | 0.0834 | 1.80518 / 25.42 | element 11 |
| 21 | 1.308194 | 0.3391 | 1.497 / 81.54 | element 12 |
| 22 | -4.948323 | 0.0167 | air |  |
| 23 | 2.586251 | 0.0834 | 1.80518 / 25.42 | element 13 |
| 24 | 1.772978 | 0.0667 | air |  |
| 25 | 2.783511 | 0.5169 | 1.497 / 81.54 | element 14 |
| 26 | -1.199272 | 0.0834 | 1.80518 / 25.42 | element 15 |
| 27 | -2.830583 | 0.0395 | air |  |
| 28 | 12.978024 | 0.3613 | 1.72342 / 37.95 | element 16 |
| 29 | -3.472502 | 1.3896 | air |  |
| 30 | infinity | 0.1278 | 1.5168 / 64.2 |  |
| 31 | infinity | 0.3756 | air | to the image |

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
