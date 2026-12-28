# Wide-angle lens, 6 elements, 10 mm, f/2

- lens: US8237842B2/table-1
- source: US8237842B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2
- half_field_deg: 77.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide-angle lens and imaging apparatus
equipped therewith". It has 6 elements with spherical surfaces only. The focal length is 10 mm at
f/2, with a half field of 77.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.61733 | 5.11843 | 1.863632 / 40.766 | element 1 |
| 2 | 19.67182 | 5.46183 | air |  |
| 3 | 38.11564 | 4.98634 | 1.863632 / 40.766 | element 2 |
| 4 | 12.86968 | 9.39515 | air |  |
| 5 | 42.74427 | 14.83475 | 1.904013 / 17.984 | element 3 |
| 6 | -105.04955 | 4.90516 | air |  |
| 7 | infinity | 0.42654 | air | stop |
| 8 | 554.40139 | 3.83882 | 1.904013 / 17.984 | element 4 |
| 9 | 14.33586 | 14.92874 | 1.757942 / 49.599 | element 5 |
| 10 | -28.51705 | 0.42654 | air |  |
| 11 | 34.708 | 9.70419 | 1.88704 / 20.881 | element 6 |
| 12 | -577.5101 | 21.11575 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 77.5 deg | 12.494 | mm | 0.25 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
