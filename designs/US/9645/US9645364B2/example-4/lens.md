# Wide-angle lens, 9 elements, 1 mm, f/2.55

- lens: US9645364B2/example-4
- source: US9645364B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.55
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.55, with a half field
of 92.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 92.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.2695 | 0.362 | 2.001 / 29.13 | element 1 |
| 2 | 3.9063 | 1.4534 | air |  |
| 3 | 8.2551 | 0.2877 | 1.7725 / 49.6 | element 2 |
| 4 | 2.3345 | 1.621 | air |  |
| 5 | -36.767 | 0.2877 | 1.59349 / 67 | element 3 |
| 6 | 3.07 | 1.5382 | air |  |
| 7 | 5.3464 | 1.7259 | 1.85478 / 24.8 | element 4 |
| 8 | -5.9516 | 0.3684 | air |  |
| 9 | -4.4423 | 1.6555 | 1.54072 / 47.23 | element 5 |
| 10 | 7.4541 | 0.0602 | air |  |
| 11 | infinity | 0.038 | air | stop |
| 12 | 5.6561 | 1.2398 | 1.437 / 95.1 | element 6 |
| 13 | -1.1961 | 0.5234 | 1.84666 / 23.78 | element 7 |
| 14 | -1.8749 | 0.1209 | air |  |
| 15 | 3.5117 | 1.0061 | 1.84666 / 23.78 | element 8 |
| 16 | 1.7785 | 2.0944 | 1.618 / 63.33 | element 9 |
| 17 | -20.3091 | 0.1798 | air |  |
| 18 | infinity | 0.5394 | 1.5168 / 64.2 |  |
| 19 | infinity | 1.5008 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.04 | mm | 0.00816 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
