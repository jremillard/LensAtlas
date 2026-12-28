# Camera lens, 14 elements, 10 mm, f/2.2

- lens: US9541743B2/example-13
- source: US9541743B2
- example: Example 13, TABLE-US-00027 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.2
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 10 mm at
f/2.2, with a half field of 24.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.5846 | 2.854 | 1.65844 / 50.88 | element 1 |
| 2 | -107.8708 | 0.08 | air |  |
| 3 | 37.8639 | 1.588 | 1.63854 / 55.38 | element 2 |
| 4 | 13.5679 | 4.139 | air |  |
| 5 | -22.8666 | 0.767 | 1.80518 / 25.42 | element 3 |
| 6 | 28.5108 | 3.095 | air |  |
| 7 | -19.1843 | 1.195 | 1.62299 / 58.16 | element 4 |
| 8 | 97.461 | 3.17 | 1.738 / 32.26 | element 5 |
| 9 | -18.2143 | 16.052 | air |  |
| 10 | 31.0575 | 2.22 | 1.72047 / 34.71 | element 6 |
| 11 | -82.1902 | 5.205 | air |  |
| 12 | -53.7384 | 0.71 | 1.62588 / 35.7 | element 7 |
| 13 | 521.601 | 20.853 | air |  |
| 14 | 26.9488 | 1.64 | 1.497 / 81.54 | element 8 |
| 15 | -66.8006 | 0.794 | air |  |
| 16 | infinity | 1.985 | air | stop |
| 17 | -20.6337 | 1.191 | 1.51742 / 52.43 | element 9 |
| 18 | 16.1202 | 0.578 | air |  |
| 19 | 63.905 | 3.273 | 1.48749 / 70.24 | element 10 |
| 20 | -8.0167 | 0.02 | air |  |
| 21 | -7.9511 | 1.195 | 1.7725 / 49.6 | element 11 |
| 22 | 32.0361 | 3.187 | 1.497 / 81.54 | element 12 |
| 23 | -16.6166 | 1.182 | air |  |
| 24 | 86.6528 | 4.268 | 1.497 / 81.54 | element 13 |
| 25 | -14.4437 | 0.474 | air |  |
| 26 | 35.0914 | 1.985 | 1.497 / 81.54 | element 14 |
| 27 | -70.4236 | 7.152 | air |  |
| 28 | infinity | 27.789 | 1.51633 / 64.14 |  |
| 29 | infinity | 1.191 | 1.50847 / 61.19 |  |
| 30 | infinity | 0.001684 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
