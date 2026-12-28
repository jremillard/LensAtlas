# Camera lens, 16 elements, 79.99 mm, f/4.77

- lens: US10254520B2/example-2
- source: US10254520B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 79.99
- f_number: 4.77
- half_field_deg: 15.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable power optical system, optical device,
and manufacturing method for variable power optical system". It has 16 elements with spherical
surfaces only. The focal length is 79.99 mm at f/4.77, with a half field of 15.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.02 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.379 | 5.582 | 1.59319 / 67.9 | element 1 |
| 2 | -141.786 | 1 | 1.95 / 29.37 | element 2 |
| 3 | -289.688 | 1 | air |  |
| 4 | 260.411 | 1 | 1.603 / 65.44 | element 3 |
| 5 | 49.251 | 4.145 | air |  |
| 6 | -183.001 | 2.112 | 1.84666 / 23.8 | element 4 |
| 7 | -78.823 | 5.929 | air |  |
| 8 | -76.924 | 1 | 1.49782 / 82.57 | element 5 |
| 9 | 114.526 | 30.888 | air |  |
| 10 | 39.151 | 2.066 | 1.7552 / 27.57 | element 6 |
| 11 | 61.977 | 4.738 | air |  |
| 12 | -33.49 | 3.682 | 1.902 / 25.26 | element 7 |
| 13 | -20.411 | 1 | 1.79504 / 28.69 | element 8 |
| 14 | -96.289 | 11.661 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 109.097 | 3.528 | 1.7859 / 44.17 | element 9 |
| 17 | -101.454 | 0.694 | air |  |
| 18 | 120.761 | 1 | 1.834 / 37.18 | element 10 |
| 19 | 30.639 | 6.308 | 1.49782 / 82.57 | element 11 |
| 20 | -110.561 | 32.16 | air |  |
| 21 | -39.642 | 1 | 1.74077 / 27.74 | element 12 |
| 22 | -60.559 | 0.1 | air |  |
| 23 | 49.953 | 7.784 | 1.59319 / 67.9 | element 13 |
| 24 | -136.144 | 1 | air |  |
| 25 | 135.022 | 1 | 1.72 / 43.61 | element 14 |
| 26 | 45.084 | 8.56 | air |  |
| 27 | 151.175 | 1.873 | 1.84666 / 23.8 | element 15 |
| 28 | -835.27 | 38.079 | air |  |
| 29 | -29.388 | 1 | 1.456 / 91.36 | element 16 |
| 30 | -45.581 | 39.004766 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 79.99 | mm | 0.32 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.99 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.02 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
