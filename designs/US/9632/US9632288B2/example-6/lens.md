# Camera lens, 6 elements, 4.98 mm

- lens: US9632288B2/example-6
- source: US9632288B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.98
- f_number: 1.9
- half_field_deg: 26.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.98 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.6671 | 1.80002 | 1.755 / 52.3 | element 1 |
| 2 | 2.7956 | 1.35002 | air |  |
| 3 | 12.0154 | 2.20002 | 1.618 / 63.3 | element 2 |
| 4 | -52.055 | 0.25 | air |  |
| 5 | infinity | 1.32455 | air | stop |
| 6 | 30.9952 | 1.20002 | 1.9229 / 18.9 | element 3 |
| 7 | 8.9401 | 0.46002 | air |  |
| 8 | infinity | 2.59995 | 1.883 / 40.8 | element 4 |
| 9 | -5.8769 | 0.10724 | air |  |
| 10 | 7.9636 | 3.04999 | 1.618 / 63.3 | element 5 |
| 11 | -7.9636 | 0.79999 | air |  |
| 12 | -8.5429 | 0.85006 | 1.9591 / 17.5 | element 6 |
| 13 | -82.9671 | 0.4 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 4.05296 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.98 | mm | 0.0199 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
