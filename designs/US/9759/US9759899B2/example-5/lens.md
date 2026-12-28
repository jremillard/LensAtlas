# Camera lens, 17 elements, 8.206 mm, f/1.26

- lens: US9759899B2/example-5
- source: US9759899B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.206
- f_number: 1.26
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements with spherical surfaces only. The focal length is 8.206 mm at f/1.26, with a half field of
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
| 1 | 64.48071 | 1.6 | 2.001 / 25.46 | element 1 |
| 2 | 44.43341 | 8.4768 | 1.595 / 67.73 | element 2 |
| 3 | -367.32079 | 0.01 | air |  |
| 4 | 41.66625 | 5.5141 | 1.497 / 81.61 | element 3 |
| 5 | 129.40447 | 0.867 | air |  |
| 6 | infinity | 0.8 | 2.001 / 29.13 | element 4 |
| 7 | 16.69774 | 3.9867 | air |  |
| 8 | -70.05994 | 0.81 | 1.613 / 44.27 | element 5 |
| 9 | 18.36168 | 4.3458 | 2.104 / 17.02 | element 6 |
| 10 | -320.36402 | 0.6421 | air |  |
| 11 | -60.9144 | 0.7501 | 2.104 / 17.02 | element 7 |
| 12 | 210.36913 | 32.956 | air |  |
| 13 | -24.57051 | 0.7598 | 1.541 / 47.2 | element 8 |
| 14 | 55.46947 | 1.472 | 2.003 / 19.32 | element 9 |
| 15 | 125.32931 | 5.636 | air |  |
| 16 | -104.2431 | 3.0346 | 1.9 / 37.37 | element 10 |
| 17 | -23.40188 | 1 | air |  |
| 18 | infinity | 2.5 | air | stop |
| 19 | 24.99978 | 2.7132 | 1.497 / 81.61 | element 11 |
| 20 | 86.90996 | 0.1 | air |  |
| 21 | 19.21931 | 5.0002 | 1.538 / 74.7 | element 12 |
| 22 | -64.98833 | 0.9639 | air |  |
| 23 | -25.83592 | 1 | 1.923 / 18.9 | element 13 |
| 24 | 120.45343 | 7.5001 | air |  |
| 25 | -107.59119 | 2.9425 | 2.003 / 19.32 | element 14 |
| 26 | -23.20531 | 0.1 | air |  |
| 27 | infinity | 1 | 1.752 / 25.05 | element 15 |
| 28 | 13.88882 | 2.5001 | air |  |
| 29 | 43.17006 | 2.4998 | 1.697 / 55.53 | element 16 |
| 30 | -43.17006 | 0.1 | air |  |
| 31 | 17.79155 | 2.5307 | 1.497 / 81.61 | element 17 |
| 32 | infinity | 0 | air |  |
| 33 | infinity | 4 | 1.516 / 64.05 |  |
| 34 | infinity | 10.002034 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.206 | mm | 0.0328 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
