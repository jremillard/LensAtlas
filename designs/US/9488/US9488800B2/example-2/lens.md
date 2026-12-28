# Wide-angle lens, 14 elements, 24.28 mm, f/4.95

- lens: US9488800B2/example-2
- source: US9488800B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.28
- f_number: 4.95
- half_field_deg: 52.15
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 14 elements with spherical surfaces only. The focal length is 24.28 mm at f/4.95, with a half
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
| 1 | 50 | 5.73 | 1.7725 / 49.6 | element 1 |
| 2 | 86.528 | 0.16 | air |  |
| 3 | 29.837 | 1.68 | 1.95906 / 17.5 | element 2 |
| 4 | 15.927 | 6.57 | air |  |
| 5 | 38.462 | 1.3 | 1.883 / 40.8 | element 3 |
| 6 | 16.395 | 3.78 | air |  |
| 7 | 50.218 | 1.2 | 1.883 / 40.8 | element 4 |
| 8 | 25.4 | 1.98 | air |  |
| 9 | 100 | 16.95 | 1.54072 / 47.2 | element 5 |
| 10 | -25.612 | 0.16 | air |  |
| 11 | -44.023 | 8 | 1.6968 / 55.5 | element 6 |
| 12 | 20 | 0.18 | air |  |
| 13 | 22.765 | 5.89 | 1.902 / 25.1 | element 7 |
| 14 | -11.294 | 1.01 | 1.84666 / 23.9 | element 8 |
| 15 | -68.841 | 2.71 | air |  |
| 16 | infinity | 12.04 | air | stop |
| 17 | -313.036 | 1 | 1.804 / 46.6 | element 9 |
| 18 | 65.308 | 0.16 | air |  |
| 19 | 25.177 | 4.67 | 1.58144 / 40.7 | element 10 |
| 20 | -50.559 | 0.2 | air |  |
| 21 | 187.831 | 1.13 | 2.00069 / 25.5 | element 11 |
| 22 | 17.501 | 13.04 | 1.497 / 81.6 | element 12 |
| 23 | -14.923 | 1.25 | 1.883 / 40.8 | element 13 |
| 24 | -32.871 | 0.16 | air |  |
| 25 | -80.603 | 5.88 | 1.618 / 63.4 | element 14 |
| 26 | -25.374 | 57 | air |  |
| 27 | infinity | 1.74 | 1.5168 / 64.2 |  |
| 28 | infinity | 2.857976 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.28 | mm | 0.0971 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 61.04 | mm | 0.244 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.15 deg | 30.5 | mm | 0.61 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
