# Camera lens, 17 elements, 8.204 mm, f/1.26

- lens: US9759899B2/example-6
- source: US9759899B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.204
- f_number: 1.26
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements with spherical surfaces only. The focal length is 8.204 mm at f/1.26, with a half field of
27.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.78578 | 1.6 | 2.001 / 25.46 | element 1 |
| 2 | 44.16568 | 8.5055 | 1.595 / 67.73 | element 2 |
| 3 | -374.90329 | 0.01 | air |  |
| 4 | 41.66598 | 5.4766 | 1.497 / 81.61 | element 3 |
| 5 | 127.40187 | 0.864 | air |  |
| 6 | infinity | 0.8 | 2.001 / 29.13 | element 4 |
| 7 | 16.76586 | 4.0537 | air |  |
| 8 | -62.75571 | 0.81 | 1.613 / 44.27 | element 5 |
| 9 | 19.07213 | 4.069 | 2.104 / 17.02 | element 6 |
| 10 | -1633.98156 | 0.7997 | air |  |
| 11 | -58.44333 | 0.7501 | 2.104 / 17.02 | element 7 |
| 12 | -2500.0166 | 32.642 | air |  |
| 13 | -24.82363 | 0.7598 | 1.541 / 47.2 | element 8 |
| 14 | 49.06199 | 1.5009 | 2.003 / 19.32 | element 9 |
| 15 | 103.63139 | 5.9 | air |  |
| 16 | -103.24697 | 3.0136 | 1.9 / 37.37 | element 10 |
| 17 | -23.39051 | 1 | air |  |
| 18 | infinity | 2.5 | air | stop |
| 19 | 25.00011 | 2.7961 | 1.497 / 81.61 | element 11 |
| 20 | 92.66328 | 0.1 | air |  |
| 21 | 19.11537 | 5.0002 | 1.538 / 74.7 | element 12 |
| 22 | -65.61967 | 0.9538 | air |  |
| 23 | -26.00553 | 1 | 1.923 / 18.9 | element 13 |
| 24 | 105.48496 | 7.5 | air |  |
| 25 | -112.30593 | 2.956 | 2.003 / 19.32 | element 14 |
| 26 | -23.19193 | 0.1 | air |  |
| 27 | infinity | 1 | 1.752 / 25.05 | element 15 |
| 28 | 13.88894 | 2.5 | air |  |
| 29 | 43.21276 | 2.4998 | 1.697 / 55.53 | element 16 |
| 30 | -43.21276 | 0.1 | air |  |
| 31 | 17.79289 | 2.5313 | 1.497 / 81.61 | element 17 |
| 32 | infinity | 0 | air |  |
| 33 | infinity | 4 | 1.516 / 64.05 |  |
| 34 | infinity | 9.983334 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.204 | mm | 0.0328 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
