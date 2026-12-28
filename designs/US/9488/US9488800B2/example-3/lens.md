# Wide-angle lens, 14 elements, 24.28 mm, f/4.95

- lens: US9488800B2/example-3
- source: US9488800B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.28
- f_number: 4.95
- half_field_deg: 52.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 14 elements with spherical surfaces only. The focal length is 24.28 mm at f/4.95, with a half
field of 52.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 5.85 | 1.7725 / 49.6 | element 1 |
| 2 | 87.985 | 0.16 | air |  |
| 3 | 30.776 | 1.68 | 1.95906 / 17.5 | element 2 |
| 4 | 15.91 | 6.57 | air |  |
| 5 | 38.462 | 1.3 | 1.883 / 40.8 | element 3 |
| 6 | 16.532 | 3.66 | air |  |
| 7 | 47.455 | 1.2 | 1.883 / 40.8 | element 4 |
| 8 | 25.794 | 1.97 | air |  |
| 9 | 100.003 | 18.61 | 1.60342 / 38 | element 5 |
| 10 | -26.507 | 0.16 | air |  |
| 11 | -51.626 | 6.96 | 1.7495 / 35.3 | element 6 |
| 12 | 20 | 0.18 | air |  |
| 13 | 23.064 | 5.2 | 2.00272 / 19.3 | element 7 |
| 14 | -10.819 | 1 | 1.94595 / 18 | element 8 |
| 15 | -131.867 | 2.7 | air |  |
| 16 | infinity | 11.1 | air | stop |
| 17 | -213.193 | 1 | 1.804 / 46.6 | element 9 |
| 18 | 66.347 | 0.16 | air |  |
| 19 | 25.041 | 4.5 | 1.58144 / 40.7 | element 10 |
| 20 | -50.688 | 0.2 | air |  |
| 21 | 202.058 | 1.13 | 2.00069 / 25.5 | element 11 |
| 22 | 17.599 | 13.44 | 1.497 / 81.6 | element 12 |
| 23 | -14.521 | 1.25 | 1.883 / 40.8 | element 13 |
| 24 | -30.441 | 0.16 | air |  |
| 25 | -86.737 | 6.54 | 1.618 / 63.4 | element 14 |
| 26 | -25.346 | 57 | air |  |
| 27 | infinity | 1.74 | 1.5168 / 64.2 |  |
| 28 | infinity | 2.899819 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.28 | mm | 0.0971 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 60.98 | mm | 0.244 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.05 deg | 30.5 | mm | 0.61 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
