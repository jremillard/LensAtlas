# Camera lens, 6 elements, 10.1 mm

- lens: US9753256B2/example-8
- source: US9753256B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.1
- f_number: 2
- half_field_deg: 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 10.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13 | 1.29999 | 1.5891 / 61.1 | element 1 |
| 2 | 6.7473 | 1.69999 | air |  |
| 3 | 32.8984 | 2.29999 | 1.618 / 63.3 | element 2 |
| 4 | -14.2287 | 0.19999 | air |  |
| 5 | 5.554 | 2.5 | 1.883 / 40.8 | element 3 |
| 6 | 8.4699 | 0.5 | air |  |
| 7 | infinity | 0.34338 | air | stop |
| 8 | -112.8004 | 0.8 | 1.9229 / 18.9 | element 4 |
| 9 | 5.8224 | 0.8 | air |  |
| 10 | -10.0632 | 2.5 | 1.883 / 40.8 | element 5 |
| 11 | -6.475 | 0.2 | air |  |
| 12 | 8.6908 | 2.3 | 1.618 / 63.3 | element 6 |
| 13 | -80 | 5.95709 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.1 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
