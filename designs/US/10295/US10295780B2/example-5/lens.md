# Telephoto lens, 15 elements, 78.03 mm, f/2.89

- lens: US10295780B2/example-5
- source: US10295780B2
- example: Example 5, TABLE-US-00016 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.03
- f_number: 2.89
- half_field_deg: 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements with spherical surfaces only. The focal length is 78.03 mm at f/2.89, with a half
field of 10.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.4288 | 4 | 1.804 / 46.58 | element 1 |
| 2 | -121.4288 | 0.1 | air |  |
| 3 | 36.7569 | 3.99 | 1.53775 / 74.7 | element 2 |
| 4 | 193.3916 | 1.19 | air |  |
| 5 | -159.9908 | 1.1 | 1.6727 / 32.1 | element 3 |
| 6 | 24.0649 | 3.5 | air |  |
| 7 | 26.6908 | 5.33 | 1.618 / 63.33 | element 4 |
| 8 | -124.4782 | 2.02 | air |  |
| 9 | -152.3447 | 0.92 | 1.51742 / 52.43 | element 5 |
| 10 | 24.1257 | 2.92 | air |  |
| 11 | -124.7857 | 0.89 | 1.83481 / 42.72 | element 6 |
| 12 | 24.6072 | 3.53 | 2.00069 / 25.46 | element 7 |
| 13 | 228.5168 | 17.66 | air |  |
| 14 | infinity | 19.75 | air | stop |
| 15 | 1205.1409 | 3.55 | 1.43875 / 94.94 | element 8 |
| 16 | -38.5291 | 0.1 | air |  |
| 17 | 39.963 | 6 | 1.497 / 81.54 | element 9 |
| 18 | -28.4 | 1.01 | 1.74077 / 27.79 | element 10 |
| 19 | -54.8549 | 6.54 | air |  |
| 20 | -53.7791 | 3.65 | 1.92119 / 23.96 | element 11 |
| 21 | -22.1703 | 0.96 | 1.6935 / 53.2 | element 12 |
| 22 | 28.2097 | 3.84 | air |  |
| 23 | 36.4763 | 5.6 | 1.72 / 41.98 | element 13 |
| 24 | -59.9309 | 2.5 | air |  |
| 25 | -39.3483 | 3.15 | 1.883 / 40.76 | element 14 |
| 26 | -23.4945 | 1.01 | 1.80809 / 22.76 | element 15 |
| 27 | -461.5772 | 28.19 | air |  |
| 28 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.03 | mm | 0.312 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
