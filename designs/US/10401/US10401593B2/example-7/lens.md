# Camera lens, 9 elements, 16.027 mm, f/1.85

- lens: US10401593B2/example-7
- source: US10401593B2
- example: Example 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.027
- f_number: 1.85
- half_field_deg: 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 16.027 mm at f/1.85, with a half field of
19.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.17511 | 3.2 | 1.51823 / 58.9 | element 1 |
| 2 | 11.693 | 2.5 | air |  |
| 3 | infinity | 1.4 | 1.51742 / 52.43 | element 2 |
| 4 | 13.52572 | 5.88 | air |  |
| 5 | 28.52199 | 4.5 | 1.8515 / 40.78 | element 3 |
| 6 | -12.742 | 2.26 | 1.6727 / 32.1 | element 4 |
| 7 | -68.26887 | 8.5 | air |  |
| 8 | infinity | 0.92 | air | stop |
| 9 | 12.15069 | 4.3 | 1.8515 / 40.78 | element 5 |
| 10 | 86.04219 | 0.3 | air |  |
| 11 | infinity | 1.5 | 1.76182 / 26.52 | element 6 |
| 12 | 9.24776 | 1.78 | air |  |
| 13 | 481.54314 | 5.29 | 1.618 / 63.33 | element 7 |
| 14 | -8.196 | 1.41 | 2.00069 / 25.46 | element 8 |
| 15 | -16.34972 | 1.7 | air |  |
| 16 | 50.36544 | 2.8 | 1.95375 / 32.32 | element 9 |
| 17 | -50.36544 | 5 | air |  |
| 18 | infinity | 1 | 1.5168 / 64.2 |  |
| 19 | infinity | 6.861 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.027 | mm | 0.0641 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
