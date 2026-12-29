# Camera lens, 7 elements, 4.98 mm

- lens: US9507127B2/example-11
- source: US9507127B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.98
- f_number: 1.6
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.98 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.5001 | 0.8169 | 1.755 / 52.3 | element 1 |
| 2 | 3.7724 | 1.5 | air |  |
| 3 | 15.2531 | 2.1998 | 1.883 / 40.8 | element 2 |
| 4 | -39.228 | 0.2497 | air |  |
| 5 | 8.5962 | 2.0854 | 1.618 / 63.3 | element 3 |
| 6 | -34.8086 | 0.2 | air |  |
| 7 | infinity | 0.7498 | air | stop |
| 8 | -80.2577 | 0.8876 | 1.9229 / 18.9 | element 4 |
| 9 | 8.581 | 0.5 | air |  |
| 10 | -101.4073 | 2.5995 | 1.9037 / 31.3 | element 5 |
| 11 | -6.9601 | 0.1072 | air |  |
| 12 | 5.766 | 3.0003 | 1.618 / 63.3 | element 6 |
| 13 | -11.2633 | 1.2264 | air |  |
| 14 | -6.8653 | 0.8503 | 1.9591 / 17.5 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.57427 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.98 | mm | 0.0199 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
