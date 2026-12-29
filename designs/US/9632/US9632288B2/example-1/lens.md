# Camera lens, 6 elements, 4.21 mm

- lens: US9632288B2/example-1
- source: US9632288B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 1.8
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.21 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3645 | 1.50001 | 1.7725 / 49.6 | element 1 |
| 2 | 2.8412 | 1.7 | air |  |
| 3 | 19.8425 | 2.73472 | 1.883 / 40.8 | element 2 |
| 4 | -8.5729 | 0.25002 | air |  |
| 5 | infinity | 1.2978 | air | stop |
| 6 | 24.9302 | 0.8 | 1.9229 / 18.9 | element 3 |
| 7 | 7.1108 | 0.5 | air |  |
| 8 | infinity | 2.6 | 1.7725 / 49.6 | element 4 |
| 9 | -5.7288 | 0.10724 | air |  |
| 10 | 7.6421 | 3 | 1.618 / 63.3 | element 5 |
| 11 | -7.6422 | 1.00004 | air |  |
| 12 | -7.0265 | 0.80002 | 1.9229 / 18.9 | element 6 |
| 13 | -49.9721 | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.49157 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
