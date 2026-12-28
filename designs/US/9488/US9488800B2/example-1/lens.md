# Wide-angle lens, 14 elements, 24.26 mm, f/4.95

- lens: US9488800B2/example-1
- source: US9488800B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.26
- f_number: 4.95
- half_field_deg: 52.15
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 14 elements with spherical surfaces only. The focal length is 24.26 mm at f/4.95, with a half
field of 52.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.008 | 5.75 | 1.7725 / 49.6 | element 1 |
| 2 | 87.2 | 0.16 | air |  |
| 3 | 29.865 | 1.68 | 1.95906 / 17.5 | element 2 |
| 4 | 15.831 | 6.55 | air |  |
| 5 | 38.477 | 1.3 | 1.883 / 40.8 | element 3 |
| 6 | 16.232 | 3.88 | air |  |
| 7 | 53.808 | 1.21 | 1.883 / 40.8 | element 4 |
| 8 | 27.161 | 1.94 | air |  |
| 9 | 133.93 | 19.98 | 1.51742 / 52.4 | element 5 |
| 10 | -25.333 | 0.16 | air |  |
| 11 | -55.977 | 4.59 | 1.6516 / 58.5 | element 6 |
| 12 | 19.958 | 0.17 | air |  |
| 13 | 22.48 | 6.07 | 1.84666 / 23.9 | element 7 |
| 14 | -11.127 | 1.01 | 1.8081 / 22.8 | element 8 |
| 15 | -84.935 | 2.71 | air |  |
| 16 | infinity | 11.86 | air | stop |
| 17 | -314.75 | 1 | 1.804 / 46.6 | element 9 |
| 18 | 75.464 | 0.16 | air |  |
| 19 | 26.324 | 5.98 | 1.54814 / 45.8 | element 10 |
| 20 | -49.905 | 0.2 | air |  |
| 21 | 114.38 | 1.13 | 2.00069 / 25.5 | element 11 |
| 22 | 18.06 | 12.65 | 1.497 / 81.6 | element 12 |
| 23 | -15.408 | 1.25 | 1.883 / 40.8 | element 13 |
| 24 | -34.861 | 0.18 | air |  |
| 25 | -71.558 | 5.16 | 1.618 / 63.4 | element 14 |
| 26 | -25.648 | 57 | air |  |
| 27 | infinity | 1.74 | 1.5168 / 64.2 |  |
| 28 | infinity | 2.837361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.26 | mm | 0.097 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 61.05 | mm | 0.244 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.15 deg | 30.5 | mm | 0.61 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
