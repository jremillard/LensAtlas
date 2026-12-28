# Camera lens, 15 elements, 87 mm, f/1.42

- lens: US12831104B2/example-1
- source: US12831104B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87
- f_number: 1.42
- half_field_deg: 14.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 15 elements with spherical surfaces only. The focal length
is 87 mm at f/1.42, with a half field of 14.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.1425 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.6342 | 5.43 | 1.9591 / 17.47 | element 1 |
| 2 | 132.1539 | 0.116 | air |  |
| 3 | 55.3642 | 5.244 | 2.001 / 29.13 | element 2 |
| 4 | 89.6665 | 0.1 | air |  |
| 5 | 40.4445 | 8.778 | 1.5503 / 75.49 | element 3 |
| 6 | 140 | 1.2 | 1.8548 / 24.8 | element 4 |
| 7 | 29.5861 | 5.36 | air |  |
| 8 | 63.3783 | 1.2 | 1.9229 / 20.88 | element 5 |
| 9 | 31.8132 | 0.1 | air |  |
| 10 | 31.2943 | 8.078 | 1.7292 / 54.67 | element 6 |
| 11 | 237.3897 | 2.787 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 438.34 | 1.2 | 1.5163 / 64.14 | element 7 |
| 14 | 38.4472 | 19.979 | air |  |
| 15 | -65.9934 | 1.2 | 1.7783 / 23.91 | element 8 |
| 16 | 39.9168 | 8.673 | 1.804 / 46.53 | element 9 |
| 17 | -723.3882 | 0.1 | air |  |
| 18 | 70 | 9.587 | 1.816 / 46.62 | element 10 |
| 19 | -124.9732 | 0.1 | air |  |
| 20 | 135.5192 | 4.257 | 1.9591 / 17.47 | element 11 |
| 21 | -631.3761 | 2.293 | air |  |
| 22 | -255.5306 | 1.2 | 1.6989 / 30.13 | element 12 |
| 23 | 1196.1373 | 10.82 | air |  |
| 24 | 148.6618 | 10.553 | 1.9591 / 17.47 | element 13 |
| 25 | -40.7482 | 1 | 1.8929 / 20.36 | element 14 |
| 26 | -348.6817 | 5.247 | air |  |
| 27 | -43.6865 | 1.2 | 1.7783 / 23.91 | element 15 |
| 28 | -175.9036 | 9.113 | air |  |
| 29 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 30 | infinity | 0.996913 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87 | mm | 0.348 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.1425 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
