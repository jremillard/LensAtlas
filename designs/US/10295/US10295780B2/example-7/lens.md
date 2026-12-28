# Telephoto lens, 15 elements, 77.72 mm, f/2.89

- lens: US10295780B2/example-7
- source: US10295780B2
- example: Example 7, TABLE-US-00022 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.72
- f_number: 2.89
- half_field_deg: 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements with spherical surfaces only. The focal length is 77.72 mm at f/2.89, with a half
field of 10.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.0803 | 4.03 | 1.72 / 43.69 | element 1 |
| 2 | -112.1842 | 0.1 | air |  |
| 3 | 38.7577 | 3.96 | 1.618 / 63.33 | element 2 |
| 4 | 282.872 | 1 | air |  |
| 5 | -288.658 | 1.1 | 1.80518 / 25.42 | element 3 |
| 6 | 25.6398 | 2.37 | air |  |
| 7 | 27.9652 | 4.45 | 1.8515 / 40.78 | element 4 |
| 8 | 515.5395 | 2.57 | air |  |
| 9 | -413.1115 | 0.92 | 1.58144 / 40.75 | element 5 |
| 10 | 24.2048 | 2.83 | air |  |
| 11 | -2515.9481 | 0.89 | 1.7495 / 35.33 | element 6 |
| 12 | 22.4465 | 3.42 | 2.00272 / 19.32 | element 7 |
| 13 | 75.6665 | 18.89 | air |  |
| 14 | infinity | 20.83 | air | stop |
| 15 | 130.8126 | 3.9 | 1.43875 / 94.94 | element 8 |
| 16 | -38.184 | 0.3 | air |  |
| 17 | 38.6845 | 5.5 | 1.53775 / 74.7 | element 9 |
| 18 | -28.9788 | 1.1 | 1.72825 / 28.46 | element 10 |
| 19 | -83.6621 | 6.54 | air |  |
| 20 | -85.22 | 3.65 | 1.92119 / 23.96 | element 11 |
| 21 | -20.886 | 0.96 | 1.804 / 46.58 | element 12 |
| 22 | 26.4316 | 4 | air |  |
| 23 | 34.8 | 5.47 | 1.85025 / 30.05 | element 13 |
| 24 | -46.3001 | 0.5 | air |  |
| 25 | -48.398 | 3.1 | 1.83481 / 42.72 | element 14 |
| 26 | -25.6673 | 1 | 1.92286 / 20.88 | element 15 |
| 27 | 108.9604 | 26.55 | air |  |
| 28 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.72 | mm | 0.311 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
