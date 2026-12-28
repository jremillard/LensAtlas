# Telephoto lens, 11 elements, 100 mm, f/1.9

- lens: US9423592B2/example-2
- source: US9423592B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 11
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
has 11 elements with spherical surfaces only. The focal length is 100 mm at f/1.9, with a half field
of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.0017 | 7.47 | 1.58913 / 61.14 | element 1 |
| 2 | -552.9237 | 0.07 | air |  |
| 3 | 45.1294 | 5.92 | 1.497 / 81.54 | element 2 |
| 4 | 95.9944 | 3.24 | air |  |
| 5 | 703.2845 | 2.26 | 1.51742 / 52.43 | element 3 |
| 6 | 26.8669 | 9.65 | 1.497 / 81.54 | element 4 |
| 7 | 118.46 | 0.07 | air |  |
| 8 | 34.6741 | 2.23 | 1.6398 / 34.46 | element 5 |
| 9 | 24.9221 | 7.88 | air |  |
| 10 | infinity | 5.89 | air | stop |
| 11 | -53.819 | 2.24 | 1.48749 / 70.23 | element 6 |
| 12 | 20.4388 | 9.82 | 1.497 / 81.54 | element 7 |
| 13 | -81.548 | 2.99 | air |  |
| 14 | 83.259 | 11.13 | 1.58913 / 61.14 | element 8 |
| 15 | -133.8019 | 2.97 | air |  |
| 16 | 33.4093 | 4.72 | 1.92286 / 20.88 | element 9 |
| 17 | 20.8144 | 4.45 | air |  |
| 18 | -61.3653 | 1.48 | 1.497 / 81.54 | element 10 |
| 19 | 36.7624 | 3.43 | air |  |
| 20 | 35.5866 | 3.94 | 1.8044 / 39.59 | element 11 |
| 21 | -140.2811 | 21.14 | air |  |
| 22 | infinity | 1.71 | 1.51633 / 64.14 |  |
| 23 | infinity | 3.68 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 25.95 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
