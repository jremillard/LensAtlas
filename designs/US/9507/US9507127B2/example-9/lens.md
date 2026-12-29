# Camera lens, 7 elements, 5.06 mm

- lens: US9507127B2/example-9
- source: US9507127B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: 1.5
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 5.06 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.8092 | 0.8001 | 1.5891 / 61.1 | element 1 |
| 2 | 4.5276 | 1.4999 | air |  |
| 3 | 20.9792 | 2.1998 | 1.9037 / 31.3 | element 2 |
| 4 | -14.4218 | 0.2496 | air |  |
| 5 | 8.8946 | 2.4999 | 1.618 / 63.3 | element 3 |
| 6 | -14.9806 | 0.2 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | -12.0425 | 0.7999 | 1.9229 / 18.9 | element 4 |
| 9 | 9.1585 | 0.5 | air |  |
| 10 | -60 | 2.3999 | 1.9037 / 31.3 | element 5 |
| 11 | -6.6846 | 0.1072 | air |  |
| 12 | 6.1427 | 3.0003 | 1.618 / 63.3 | element 6 |
| 13 | -8.9981 | 0.8502 | air |  |
| 14 | -6.9016 | 0.8502 | 1.7847 / 26.3 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.89703 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.0202 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
