# Telephoto lens, 11 elements, 1 mm, f/1.94

- lens: US9612426B2/example-1
- source: US9612426B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.94
- half_field_deg: 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 1 mm at f/1.94, with a half field
of 9.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.494234 | 0.0462 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 0.0041 | air |  |
| 3 | 0.364845 | 0.118 | 1.497 / 81.54 | element 2 |
| 4 | 2.282456 | 0.0182 | air |  |
| 5 | 0.351479 | 0.0457 | 1.5168 / 64.2 | element 3 |
| 6 | 0.478681 | 0.0364 | air |  |
| 7 | 2.081053 | 0.0209 | 1.6134 / 44.27 | element 4 |
| 8 | 0.223391 | 0.0158 | air |  |
| 9 | 0.263812 | 0.0696 | 1.618 / 63.33 | element 5 |
| 10 | 1.160473 | 0.0201 | 1.6134 / 44.27 | element 6 |
| 11 | 0.23915 | 0.069 | air |  |
| 12 | infinity | 0.1302 | air | stop |
| 13 | -0.259672 | 0.0152 | 1.84661 / 23.78 | element 7 |
| 14 | -1.510917 | 0.0506 | 1.92286 / 20.88 | element 8 |
| 15 | -0.397829 | 0.0034 | air |  |
| 16 | 1.328409 | 0.0546 | 1.48749 / 70.23 | element 9 |
| 17 | -0.394975 | 0.0804 | air |  |
| 18 | 1.072838 | 0.0352 | 1.83481 / 42.73 | element 10 |
| 19 | -1.487902 | 0.0204 | air |  |
| 20 | -1.137359 | 0.0201 | 1.6398 / 34.46 | element 11 |
| 21 | 1.137358 | 0.2672 | air |  |
| 22 | infinity | 0.0101 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.002 | air |  |
| 24 | infinity | 0.0131 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.0586 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
