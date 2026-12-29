# Camera lens, 6 elements, 9.65 mm

- lens: US9753256B2/example-13
- source: US9753256B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.65
- f_number: 1.8
- half_field_deg: 13.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 9.65 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.842 | 1.49998 | 1.5891 / 61.1 | element 1 |
| 2 | 6.5174 | 1.5 | air |  |
| 3 | -48.2171 | 2.50001 | 1.618 / 63.3 | element 2 |
| 4 | -12.4938 | 0.1 | air |  |
| 5 | 6.167 | 2.99999 | 1.8348 / 42.7 | element 3 |
| 6 | 11.9971 | 0.89995 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | -11.535 | 0.70004 | 1.9229 / 18.9 | element 4 |
| 9 | 8.822 | 0.58372 | air |  |
| 10 | infinity | 2.49999 | 1.883 / 40.8 | element 5 |
| 11 | -6.8968 | 0.10003 | air |  |
| 12 | 11.0561 | 2.20004 | 1.618 / 63.3 | element 6 |
| 13 | infinity | 4.8 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.45232 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.65 | mm | 0.0386 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
