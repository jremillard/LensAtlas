# Telephoto lens, 12 elements, 100 mm, f/1.9

- lens: US9423592B2/example-3
- source: US9423592B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 100 mm at f/1.9, with a half field
of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.6204 | 3.4 | 1.54671 / 67.5 | element 1 |
| 2 | 276.9647 | 0.07 | air |  |
| 3 | 66.7247 | 6.64 | 1.497 / 81.54 | element 2 |
| 4 | 638.4034 | 2.45 | air |  |
| 5 | 44.5807 | 4 | 1.5493 / 64.42 | element 3 |
| 6 | 65.5622 | 3.53 | air |  |
| 7 | 196.5022 | 3.26 | 1.51 / 53.26 | element 4 |
| 8 | 26.362 | 9.36 | 1.497 / 81.54 | element 5 |
| 9 | 146.5208 | 0.07 | air |  |
| 10 | 31.4791 | 2.22 | 1.55291 / 45.08 | element 6 |
| 11 | 22.4484 | 8.87 | air |  |
| 12 | infinity | 7.93 | air | stop |
| 13 | -45.1027 | 2.23 | 1.47999 / 61.9 | element 7 |
| 14 | 21.4086 | 8.22 | 1.497 / 81.54 | element 8 |
| 15 | -81.0686 | 0.07 | air |  |
| 16 | 82.6603 | 9.83 | 1.5865 / 62.33 | element 9 |
| 17 | -83.93 | 1.48 | air |  |
| 18 | 33.2678 | 4.45 | 1.84666 / 23.78 | element 10 |
| 19 | 18.9623 | 4.89 | air |  |
| 20 | -45.3174 | 2.27 | 1.497 / 81.54 | element 11 |
| 21 | 43.2152 | 3.1 | air |  |
| 22 | 36.47 | 4.23 | 1.8044 / 39.59 | element 12 |
| 23 | -100.2112 | 21.12 | air |  |
| 24 | infinity | 1.7 | 1.51633 / 64.14 |  |
| 25 | infinity | 3.73 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 25.97 | mm | 0.104 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
