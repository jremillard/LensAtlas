# Telephoto lens, 15 elements, 132.9 mm, f/1.8

- lens: US8941921B2/example-1
- source: US8941921B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 132.9
- f_number: 1.8
- half_field_deg: 9.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 15 elements with spherical surfaces only. The focal length
is 132.9 mm at f/1.8, with a half field of 9.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.5583 | 7 | 1.618 / 63.37 | element 1 |
| 2 | -540.2614 | 0.2 | air |  |
| 3 | 103.9713 | 7 | 1.618 / 63.37 | element 2 |
| 4 | 438.0518 | 0.2 | air |  |
| 5 | 70.4602 | 12 | 1.49782 / 82.51 | element 3 |
| 6 | -296.9672 | 3 | 1.834807 / 42.72 | element 4 |
| 7 | 138.0366 | 9.005 | air |  |
| 8 | 62.1858 | 2.5 | 1.800999 / 34.96 | element 5 |
| 9 | 38.2633 | 12 | 1.49782 / 82.51 | element 6 |
| 10 | -456.2726 | 3 | air |  |
| 11 | -496.4748 | 2.5 | 1.58313 / 59.39 | element 7 |
| 12 | 45.5419 | 4.281 | air |  |
| 13 | 357.564 | 4 | 1.84666 / 23.78 | element 8 |
| 14 | -110.4606 | 2 | 1.658441 / 50.89 | element 9 |
| 15 | 46.8715 | 15.123 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | 173.9463 | 2 | 1.72825 / 28.46 | element 10 |
| 18 | 35.3526 | 7.5 | 1.834807 / 42.72 | element 11 |
| 19 | -111.2682 | 2 | air |  |
| 20 | -166.6361 | 4 | 1.84666 / 23.78 | element 12 |
| 21 | -42.0037 | 1.5 | 1.667551 / 41.96 | element 13 |
| 22 | 44.0612 | 7.964 | air |  |
| 23 | 55.3579 | 7.5 | 1.834807 / 42.72 | element 14 |
| 24 | -50.6631 | 2 | 1.84666 / 23.78 | element 15 |
| 25 | -1557.1808 | 42.226665 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 132.9 | mm | 0.532 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.2 | mm | 0.169 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.15 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
