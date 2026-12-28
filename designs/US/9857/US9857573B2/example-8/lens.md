# Telephoto lens, 21 elements, 144.115 mm, f/4.57

- lens: US9857573B2/example-8
- source: US9857573B2
- example: Example 8, TABLE-US-00022 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 144.115
- f_number: 4.57
- half_field_deg: 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
21 elements with spherical surfaces only. The focal length is 144.115 mm at f/4.57, with a half
field of 5.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.35539 | 2.22 | 1.816 / 46.62 | element 1 |
| 2 | 95.18081 | 8.438 | 1.497 / 81.54 | element 2 |
| 3 | -5352.69979 | 0.1 | air |  |
| 4 | 97.19575 | 7.794 | 1.497 / 81.54 | element 3 |
| 5 | 3569.72565 | 67.325 | air |  |
| 6 | -1035.11505 | 3.647 | 1.738 / 32.26 | element 4 |
| 7 | -43.87339 | 1 | 1.801 / 34.97 | element 5 |
| 8 | -192.33037 | 1 | air |  |
| 9 | -798.53909 | 1.01 | 1.72916 / 54.68 | element 6 |
| 10 | 25.08611 | 3.212 | 1.80518 / 25.42 | element 7 |
| 11 | 47.70304 | 2.731 | air |  |
| 12 | -77.4338 | 1 | 1.91082 / 35.25 | element 8 |
| 13 | 406.69358 | 16.789 | air |  |
| 14 | 95.54044 | 4.039 | 1.497 / 81.54 | element 9 |
| 15 | -60.88528 | 0.1 | air |  |
| 16 | 54.73332 | 3.551 | 1.58144 / 40.75 | element 10 |
| 17 | -222.60779 | 0.1 | air |  |
| 18 | 29.15355 | 5.233 | 1.497 / 81.54 | element 11 |
| 19 | -84.20866 | 1 | 1.9165 / 31.6 | element 12 |
| 20 | 31.50556 | 0.25 | air |  |
| 21 | 22.36049 | 5.25 | 1.717 / 47.93 | element 13 |
| 22 | -70.12504 | 1 | 1.6516 / 58.55 | element 14 |
| 23 | 19.36813 | 2.705 | air |  |
| 24 | infinity | 7.697 | air | stop |
| 25 | 35.91871 | 2.799 | 1.51742 / 52.43 | element 15 |
| 26 | 156.71491 | 1 | air |  |
| 27 | 86.24955 | 3.482 | 1.51742 / 52.43 | element 16 |
| 28 | -29.49271 | 1 | 1.61405 / 54.99 | element 17 |
| 29 | -110.87437 | 12.949 | air |  |
| 30 | 228.50744 | 1 | 1.755 / 52.32 | element 18 |
| 31 | 21.26842 | 2.6 | air |  |
| 32 | 64.84575 | 1.01 | 1.618 / 63.33 | element 19 |
| 33 | 16.32979 | 3.042 | 1.804 / 46.58 | element 20 |
| 34 | 34.0417 | 7.996 | air |  |
| 35 | 423.6305 | 4.553 | 1.788 / 47.37 | element 21 |
| 36 | -54.10936 | 28.165 | air |  |
| 37 | infinity | 2.15 | 1.54763 / 54.99 |  |
| 38 | infinity | 0.7 | 1.49784 / 54.95 |  |
| 39 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 144.115 | mm | 0.576 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
