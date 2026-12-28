# Camera lens, 9 elements, 100 mm, f/1.91

- lens: US9405095B2/example-1
- source: US9405095B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.91
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/1.91, with a half field of
12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.32644 | 8.595 | 1.744 / 44.78 | element 1 |
| 2 | 671.19394 | 0.133 | air |  |
| 3 | 56.55478 | 11.199 | 1.8061 / 33.27 | element 2 |
| 4 | 90.66373 | 6.739 | air |  |
| 5 | 144.99505 | 6.342 | 1.497 / 81.54 | element 3 |
| 6 | 655.54098 | 1.843 | 1.84661 / 23.78 | element 4 |
| 7 | 31.22907 | 19.6 | air |  |
| 8 | infinity | 10.32 | air | stop |
| 9 | -27.21338 | 1.941 | 1.51742 / 52.43 | element 5 |
| 10 | 319.36441 | 12.741 | 1.618 / 63.33 | element 6 |
| 11 | -37.41115 | 0.135 | air |  |
| 12 | 235.29912 | 5.172 | 1.71299 / 53.87 | element 7 |
| 13 | -94.97119 | 5.942 | air |  |
| 14 | 216.03099 | 10.662 | 1.497 / 81.54 | element 8 |
| 15 | -86.45397 | 3.989 | 1.58144 / 40.75 | element 9 |
| 16 | -411.54561 | 4.937 | air |  |
| 17 | infinity | 3 | 1.58832 / 41.28 |  |
| 18 | infinity | 41.066 | air |  |
| 19 | infinity | 1.333 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.267 | air |  |
| 21 | infinity | 1.733 | 1.5168 / 64.2 |  |
| 22 | infinity | 7.736 | air | to the image |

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
