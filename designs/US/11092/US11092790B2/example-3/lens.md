# Telephoto lens, 8 elements, 48.436 mm, f/2.4

- lens: US11092790B2/example-3
- source: US11092790B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.436
- f_number: 2.4
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 8 elements with spherical surfaces only. The focal length is 48.436 mm at f/2.4, with a half
field of 10.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.922 | 4.6 | 1.83481 / 42.73 | element 1 |
| 2 | 44.82386 | 0.45 | air |  |
| 3 | 18.87661 | 6.96 | 1.618 / 63.4 | element 2 |
| 4 | -35.783 | 1 | 1.60342 / 38.01 | element 3 |
| 5 | 11.32301 | 5.82 | air |  |
| 6 | infinity | 8.62 | air | stop |
| 7 | -10.83681 | 3.75 | 1.59551 / 39.23 | element 4 |
| 8 | 59.352 | 4.46 | 1.618 / 63.4 | element 5 |
| 9 | -17.0153 | 0.2 | air |  |
| 10 | infinity | 3.03 | 1.85026 / 32.27 | element 6 |
| 11 | -54.11358 | 4.57 | air |  |
| 12 | 352.20715 | 4.69 | 1.497 / 81.59 | element 7 |
| 13 | -19.122 | 1 | 1.54814 / 45.83 | element 8 |
| 14 | -37.04692 | 10 | air |  |
| 15 | infinity | 1 | 1.5168 / 64.2 |  |
| 16 | infinity | 10.542 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.436 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.201 | mm | 0.0848 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.8 deg | 9.2 | mm | 0.184 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
