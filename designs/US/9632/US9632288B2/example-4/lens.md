# Camera lens, 6 elements, 4.64 mm

- lens: US9632288B2/example-4
- source: US9632288B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.64
- f_number: 1.8
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.64 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.1155 | 1.6 | 1.9037 / 31.3 | element 1 |
| 2 | 3.1192 | 1.49997 | air |  |
| 3 | 41.2568 | 2.39996 | 1.9037 / 31.3 | element 2 |
| 4 | -8.4159 | 2.17776 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 27.2885 | 0.9 | 1.9229 / 18.9 | element 3 |
| 7 | 7.3729 | 0.4 | air |  |
| 8 | infinity | 2.40003 | 1.883 / 40.8 | element 4 |
| 9 | -5.9849 | 0.10724 | air |  |
| 10 | 6.7264 | 3.00002 | 1.618 / 63.3 | element 5 |
| 11 | -6.7149 | 0.8 | air |  |
| 12 | -5.9844 | 0.7 | 1.9229 / 18.9 | element 6 |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.6046 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.64 | mm | 0.0186 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
