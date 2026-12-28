# Camera lens, 18 elements, 72.1 mm, f/2.9

- lens: US8305687B2/embodiment-3
- source: US8305687B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.1
- f_number: 2.9
- half_field_deg: 17.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto zoom lens". It has 18
elements with spherical surfaces only. The focal length is 72.1 mm at f/2.9, with a half field of
17.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.175 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.952 | 2.2 | 1.83481 / 42.7 | element 1 |
| 2 | 73.549 | 10 | 1.48749 / 70.4 | element 2 |
| 3 | 546.771 | 0.1 | air |  |
| 4 | 74.057 | 7.5 | 1.497 / 81.6 | element 3 |
| 5 | 161.838 | 14.16 | air |  |
| 6 | 74.341 | 2.5 | 1.84666 / 23.8 | element 4 |
| 7 | 62.372 | 2.625 | air |  |
| 8 | 85.461 | 8.23 | 1.62041 / 60.3 | element 5 |
| 9 | infinity | 2.52 | air |  |
| 10 | infinity | 1.9 | 1.7552 / 27.5 | element 6 |
| 11 | 34.274 | 5.695 | air |  |
| 12 | -117.046 | 1.8 | 1.48749 / 70.4 | element 7 |
| 13 | 37.574 | 7 | 1.92286 / 20.9 | element 8 |
| 14 | infinity | 2.417 | air |  |
| 15 | -66.646 | 1.9 | 1.8061 / 40.7 | element 9 |
| 16 | infinity | 40.354 | air |  |
| 17 | -743.039 | 5 | 1.497 / 81.6 | element 10 |
| 18 | -101.925 | 0.2 | air |  |
| 19 | 120.554 | 8 | 1.48749 / 70.4 | element 11 |
| 20 | -50.222 | 2 | 1.7495 / 35 | element 12 |
| 21 | -108.301 | 11.683 | air |  |
| 22 | infinity | 1 | air | stop in the patent, stop |
| 23 | 43.248 | 2 | 1.80518 / 25.5 | element 13 |
| 24 | 25.085 | 9.5 | 1.6968 / 55.5 | element 14 |
| 25 | 63.37 | 14.035 | air |  |
| 26 | 60.234 | 13.95 | 1.84666 / 23.8 | element 15 |
| 27 | -34.954 | 3 | 1.72342 / 38 | element 16 |
| 28 | 35.829 | 6.484 | air |  |
| 29 | 53.989 | 9 | 1.48749 / 70.4 | element 17 |
| 30 | -25.86 | 2.2 | 1.84666 / 23.8 | element 18 |
| 31 | -93.097 | 56.27 | air |  |
| 32 | infinity | 3 | 1.51872 / 64.2 |  |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.1 | mm | 0.288 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
