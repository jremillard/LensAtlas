# Telephoto lens, 15 elements, 77.82 mm, f/2.88

- lens: US10295780B2/example-6
- source: US10295780B2
- example: Example 6, TABLE-US-00019 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.82
- f_number: 2.88
- half_field_deg: 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements with spherical surfaces only. The focal length is 77.82 mm at f/2.88, with a half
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
| 1 | 111.1836 | 4.26 | 1.6779 / 55.34 | element 1 |
| 2 | -111.1836 | 0.1 | air |  |
| 3 | 39.2964 | 4.1 | 1.497 / 81.54 | element 2 |
| 4 | 375.8797 | 0.88 | air |  |
| 5 | -158.1262 | 1.1 | 1.64769 / 33.79 | element 3 |
| 6 | 23.6588 | 2.36 | air |  |
| 7 | 25.763 | 5.28 | 1.6516 / 58.55 | element 4 |
| 8 | -222.4108 | 2.25 | air |  |
| 9 | -180.677 | 0.92 | 1.51742 / 52.43 | element 5 |
| 10 | 25.2874 | 2.8 | air |  |
| 11 | -190.5452 | 0.89 | 1.83481 / 42.72 | element 6 |
| 12 | 24.9519 | 3.43 | 2.00069 / 25.46 | element 7 |
| 13 | 164.4824 | 19.15 | air |  |
| 14 | infinity | 19.51 | air | stop |
| 15 | 247.0679 | 3.55 | 1.43875 / 94.94 | element 8 |
| 16 | -39.3025 | 0.1 | air |  |
| 17 | 37.7333 | 6.06 | 1.497 / 81.54 | element 9 |
| 18 | -28.3997 | 0.95 | 1.72825 / 28.46 | element 10 |
| 19 | -59.2317 | 6.54 | air |  |
| 20 | -50.1768 | 3.66 | 1.92119 / 23.96 | element 11 |
| 21 | -20.7585 | 0.96 | 1.6935 / 53.2 | element 12 |
| 22 | 26.1737 | 3.84 | air |  |
| 23 | 36.0889 | 5.22 | 1.72342 / 37.95 | element 13 |
| 24 | -52.9615 | 2.07 | air |  |
| 25 | -38.0654 | 3.15 | 1.883 / 40.76 | element 14 |
| 26 | -21.2315 | 1.01 | 1.80809 / 22.76 | element 15 |
| 27 | infinity | 26.54 | air |  |
| 28 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.82 | mm | 0.311 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
