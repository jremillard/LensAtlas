# Telephoto lens, 21 elements, 102.916 mm, f/4.12

- lens: US9857573B2/example-4
- source: US9857573B2
- example: Example 4, TABLE-US-00010 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.916
- f_number: 4.12
- half_field_deg: 7.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
21 elements with spherical surfaces only. The focal length is 102.916 mm at f/4.12, with a half
field of 7.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 261.69144 | 2.22 | 1.83481 / 42.72 | element 1 |
| 2 | 107.0388 | 9 | 1.497 / 81.54 | element 2 |
| 3 | -1029.68373 | 0.15 | air |  |
| 4 | 97.17921 | 8.7 | 1.43875 / 94.94 | element 3 |
| 5 | -32440.75797 | 47.161 | air |  |
| 6 | -405.23012 | 3.939 | 1.59551 / 39.24 | element 4 |
| 7 | -46.61633 | 1 | 1.72916 / 54.68 | element 5 |
| 8 | -99.92995 | 2.8 | air |  |
| 9 | -613.5632 | 1.01 | 1.59522 / 67.73 | element 6 |
| 10 | 29.81511 | 3 | 1.84666 / 23.78 | element 7 |
| 11 | 46.91136 | 3.549 | air |  |
| 12 | -71.42841 | 1 | 1.83481 / 42.72 | element 8 |
| 13 | 173.10115 | 32.187 | air |  |
| 14 | 81.36754 | 5.121 | 1.64 / 60.08 | element 9 |
| 15 | -58.05855 | 0.15 | air |  |
| 16 | 35.63695 | 7.01 | 1.497 / 81.54 | element 10 |
| 17 | -44.63558 | 1 | 1.91082 / 35.25 | element 11 |
| 18 | 146.58133 | 2 | air |  |
| 19 | 43.19398 | 7.01 | 1.6398 / 34.47 | element 12 |
| 20 | -24.82487 | 1 | 1.59551 / 39.24 | element 13 |
| 21 | 25.47397 | 2.681 | air |  |
| 22 | infinity | 10.237 | air | stop |
| 23 | 53.92651 | 5 | 1.497 / 81.54 | element 14 |
| 24 | -78.38535 | 0.803 | air |  |
| 25 | -33.76811 | 1 | 1.60562 / 43.71 | element 15 |
| 26 | -100.32701 | 1.5 | air |  |
| 27 | 43.03999 | 1.01 | 1.801 / 34.97 | element 16 |
| 28 | 22.43546 | 5 | 1.51742 / 52.43 | element 17 |
| 29 | -39.11154 | 7.014 | air |  |
| 30 | 117.6856 | 1 | 1.618 / 63.33 | element 18 |
| 31 | 17.30264 | 2.5 | air |  |
| 32 | -156.38439 | 1.01 | 1.497 / 81.54 | element 19 |
| 33 | 15.76729 | 4.276 | 1.66672 / 48.32 | element 20 |
| 34 | 104.6841 | 4.801 | air |  |
| 35 | 660.95421 | 3 | 1.51742 / 52.43 | element 21 |
| 36 | -79.06941 | 34.73 | air |  |
| 37 | infinity | 2.15 | 1.54763 / 54.99 |  |
| 38 | infinity | 0.7 | 1.49784 / 54.95 |  |
| 39 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.916 | mm | 0.412 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
