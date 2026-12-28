# Telephoto lens, 15 elements, 196.005 mm, f/2.89

- lens: US9557540B2/table-1
- source: US9557540B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 196.005
- f_number: 2.89
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Plurality of imaging optical systems and
image pickup apparatus using the same". It has 15 elements with spherical surfaces only. The focal
length is 196.005 mm at f/2.89, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.798 | 5.5 | 1.48749 / 70.23 | element 1 |
| 2 | 192.463 | 31.336 | air |  |
| 3 | 67.537 | 11.6 | 1.497 / 81.54 | element 2 |
| 4 | -650.917 | 2 | 1.734 / 51.47 | element 3 |
| 5 | 292.344 | 27.708 | air |  |
| 6 | 86.044 | 2 | 1.834 / 37.16 | element 4 |
| 7 | 41.513 | 9.8 | 1.48749 / 70.23 | element 5 |
| 8 | -234.925 | 1.115 | air |  |
| 9 | 45.444 | 7.9 | 1.497 / 81.54 | element 6 |
| 10 | -132.611 | 2 | 1.804 / 46.58 | element 7 |
| 11 | 72.964 | 3.759 | air |  |
| 12 | -111.443 | 2 | 1.673 / 38.15 | element 8 |
| 13 | 199.859 | 3.5 | 1.84666 / 23.78 | element 9 |
| 14 | -144.42 | 10.755 | air |  |
| 15 | infinity | 7.194 | air | stop |
| 16 | 1232.351 | 1.8 | 1.84666 / 23.78 | element 10 |
| 17 | -114.388 | 0.1 | air |  |
| 18 | -114.388 | 1 | 1.6968 / 55.53 | element 11 |
| 19 | 29.907 | 23.263 | air |  |
| 20 | -43.009 | 1 | 1.6398 / 34.46 | element 12 |
| 21 | 59.8 | 4.877 | 1.883 / 40.76 | element 13 |
| 22 | -48.263 | 0.2 | air |  |
| 23 | 93.666 | 1.2 | 1.7552 / 27.51 | element 14 |
| 24 | 34.987 | 5.875 | air |  |
| 25 | 37.03 | 4.362 | 1.5927 / 35.31 | element 15 |
| 26 | -321.365 | 32.768577 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 196.005 | mm | 0.784 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 32.764 | mm | 0.131 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
