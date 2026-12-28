# Telephoto lens, 13 elements, 75.91 mm, f/3.25

- lens: US8873160B2/example-2
- source: US8873160B2
- example: Example 2, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75.91
- f_number: 3.25
- half_field_deg: 8.35
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Taking lens system and image pickup
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is
75.91 mm at f/3.25, with a half field of 8.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.345 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8316.838 | 4.5 | 1.65231 / 32.49 | element 1 |
| 2 | -45.159 | 0.1 | air |  |
| 3 | 59.876 | 3.59 | 1.62974 / 58.85 | element 2 |
| 4 | -301.934 | 1.3 | air |  |
| 5 | -47.65 | 1.6 | 1.87324 / 34.37 | element 3 |
| 6 | -1908.805 | 0.1 | air |  |
| 7 | 25.401 | 4.06 | 1.49179 / 69.74 | element 4 |
| 8 | 295.878 | 4.81 | air |  |
| 9 | -2492.55 | 1.2 | 1.7154 / 48.47 | element 5 |
| 10 | 16.137 | 3.02 | air |  |
| 11 | -52.153 | 1.2 | 1.64041 / 33.48 | element 6 |
| 12 | 16.24 | 3.07 | 1.86343 / 34.31 | element 7 |
| 13 | -69.922 | 6.09 | air |  |
| 14 | infinity | 8 | air | stop |
| 15 | 80.673 | 2.96 | 1.50793 / 67.92 | element 8 |
| 16 | -57.818 | 0.1 | air |  |
| 17 | 44.229 | 4 | 1.69458 / 55.94 | element 9 |
| 18 | -19.099 | 1.2 | 1.85141 / 25.2 | element 10 |
| 19 | -52.733 | 0.1 | air |  |
| 20 | 54.807 | 1.2 | 1.83657 / 43.81 | element 11 |
| 21 | 15.108 | 25.52 | air |  |
| 22 | -28.418 | 1.2 | 1.488 / 70.2 | element 12 |
| 23 | 40 | 4.5 | 1.86821 / 31.76 | element 13 |
| 24 | -34.056 | 17.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75.91 | mm | 0.304 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.152 | mm | 0.0686 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 8.345 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
