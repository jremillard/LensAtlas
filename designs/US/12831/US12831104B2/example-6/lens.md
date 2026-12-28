# Camera lens, 16 elements, 79.983 mm, f/1.65

- lens: US12831104B2/example-6
- source: US12831104B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 79.983
- f_number: 1.65
- half_field_deg: 14.99
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 16 elements with spherical surfaces only. The focal length
is 79.983 mm at f/1.65, with a half field of 14.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.994 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.5878 | 4.985 | 1.963 / 24.11 | element 1 |
| 2 | 283.6905 | 0.1 | air |  |
| 3 | 63.6059 | 4.396 | 2.0033 / 28.27 | element 2 |
| 4 | 89.9017 | 3 | air |  |
| 5 | 80 | 5.55 | 1.6935 / 53.2 | element 3 |
| 6 | 383.6873 | 1.2 | 1.8929 / 20.36 | element 4 |
| 7 | 84.9195 | 5.586 | air |  |
| 8 | 48.6443 | 1 | 1.8467 / 23.78 | element 5 |
| 9 | 28.2642 | 0.248 | air |  |
| 10 | 28.4061 | 10.976 | 1.497 / 81.61 | element 6 |
| 11 | 231.2679 | 2.922 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 267.2771 | 1.5 | 1.623 / 58.16 | element 7 |
| 14 | 36.6616 | 3 | 1.859 / 22.73 | element 8 |
| 15 | 35.7069 | 18.706 | air |  |
| 16 | -36.0649 | 1 | 1.738 / 32.33 | element 9 |
| 17 | 92.6451 | 8.19 | 1.7725 / 49.62 | element 10 |
| 18 | -48.8133 | 0.1 | air |  |
| 19 | 64.0592 | 4.832 | 1.7725 / 49.6 | element 11 |
| 20 | 306.986 | 1.122 | air |  |
| 21 | 88.0545 | 5.785 | 1.9229 / 20.88 | element 12 |
| 22 | -184.9624 | 1.3 | air |  |
| 23 | 140.5931 | 1.505 | 1.691 / 54.82 | element 13 |
| 24 | 48.6168 | 8.887 | air |  |
| 25 | 83.3736 | 11.265 | 1.8515 / 40.78 | element 14 |
| 26 | -30.3564 | 1 | 1.8081 / 22.74 | element 15 |
| 27 | -217.6682 | 3.835 | air |  |
| 28 | -42.0504 | 1 | 1.7783 / 23.91 | element 16 |
| 29 | -2185.7734 | 10.111 | air |  |
| 30 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 31 | infinity | 1.002296 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 79.983 | mm | 0.32 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
