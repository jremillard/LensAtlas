# Telephoto lens, 12 elements, 100 mm, f/1.93

- lens: US9651760B2/example-1
- source: US9651760B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.93
- half_field_deg: 5.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 100 mm at f/1.93, with a half
field of 5.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 400.3424 | 6.7438 | 1.48749 / 70.24 | element 1 |
| 2 | -168.2879 | 0.3929 | air |  |
| 3 | 61.6551 | 10.2699 | 1.43875 / 94.94 | element 2 |
| 4 | -136.3968 | 1.7393 | 1.8061 / 40.93 | element 3 |
| 5 | 496.9335 | 1.4187 | air |  |
| 6 | 46.215 | 7.6391 | 1.816 / 46.62 | element 4 |
| 7 | 30.1158 | 8.3276 | 1.497 / 81.54 | element 5 |
| 8 | 514.9436 | 2.29 | air |  |
| 9 | -210.8993 | 2.7831 | 1.84666 / 23.88 | element 6 |
| 10 | -106.8861 | 5.8171 | 1.59522 / 67.73 | element 7 |
| 11 | 36.5648 | 10.41 | air |  |
| 12 | infinity | 1.6665 | air | stop |
| 13 | 31.9856 | 6.1569 | 1.883 / 40.76 | element 8 |
| 14 | 21.3768 | 8.174 | 1.59522 / 67.73 | element 9 |
| 15 | -100.3293 | 2.1109 | air |  |
| 16 | 52.742 | 4.8045 | 1.84666 / 23.88 | element 10 |
| 17 | 105.3092 | 8.0876 | 1.883 / 40.76 | element 11 |
| 18 | 16.3508 | 8.3325 | air |  |
| 19 | 19.7037 | 8.3324 | 1.48749 / 70.24 | element 12 |
| 20 | 41.1981 | 12.6433 | air |  |
| 21 | infinity | 1.111 | 1.51633 / 64.14 |  |
| 22 | infinity | 4.0962 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
