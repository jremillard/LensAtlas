# Camera lens, 17 elements, 8.192 mm, f/1.26

- lens: US9759899B2/example-4
- source: US9759899B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.192
- f_number: 1.26
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements with spherical surfaces only. The focal length is 8.192 mm at f/1.26, with a half field of
28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.0447 | 1.6 | 2.001 / 25.46 | element 1 |
| 2 | 44.29933 | 8.5032 | 1.595 / 67.73 | element 2 |
| 3 | -363.08409 | 0.01 | air |  |
| 4 | 41.66604 | 5.4632 | 1.497 / 81.61 | element 3 |
| 5 | 126.07701 | 0.876 | air |  |
| 6 | infinity | 0.8 | 2.001 / 29.13 | element 4 |
| 7 | 16.76532 | 3.9754 | air |  |
| 8 | -62.07528 | 0.81 | 1.613 / 44.27 | element 5 |
| 9 | 19.01145 | 4.1153 | 2.104 / 17.02 | element 6 |
| 10 | -722.88695 | 0.758 | air |  |
| 11 | -56.58417 | 0.7501 | 2.104 / 17.02 | element 7 |
| 12 | infinity | 32.881 | air |  |
| 13 | -24.90855 | 0.7598 | 1.541 / 47.2 | element 8 |
| 14 | 48.20901 | 1.5227 | 2.003 / 19.32 | element 9 |
| 15 | 102.90267 | 5.715 | air |  |
| 16 | -107.26944 | 3.0242 | 1.9 / 37.37 | element 10 |
| 17 | -23.53818 | 1 | air |  |
| 18 | infinity | 2.5 | air | stop |
| 19 | 24.99978 | 2.7611 | 1.497 / 81.61 | element 11 |
| 20 | 94.51535 | 0.1 | air |  |
| 21 | 19.15389 | 5.0002 | 1.538 / 74.7 | element 12 |
| 22 | -65.4212 | 0.9017 | air |  |
| 23 | -26.26519 | 1 | 1.923 / 18.9 | element 13 |
| 24 | 102.76606 | 7.5002 | air |  |
| 25 | -119.52074 | 2.9597 | 2.003 / 19.32 | element 14 |
| 26 | -23.43544 | 0.1 | air |  |
| 27 | infinity | 1 | 1.752 / 25.05 | element 15 |
| 28 | 13.88888 | 2.5002 | air |  |
| 29 | 43.76694 | 2.4998 | 1.697 / 55.53 | element 16 |
| 30 | -43.76764 | 0.1 | air |  |
| 31 | 17.65765 | 2.574 | 1.497 / 81.61 | element 17 |
| 32 | infinity | 0 | air |  |
| 33 | infinity | 4 | 1.516 / 64.05 |  |
| 34 | infinity | 9.974403 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.192 | mm | 0.0328 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
