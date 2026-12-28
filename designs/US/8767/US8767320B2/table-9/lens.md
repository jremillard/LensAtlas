# Wide-angle lens, 5 elements, 1.192 mm, f/6

- lens: US8767320B2/table-9
- source: US8767320B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.192
- f_number: 6
- half_field_deg: 72.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Hoya Corporation from the patent "Endoscope optical system and endoscope". It
has 5 elements with spherical surfaces only. The focal length is 1.192 mm at f/6, with a half field
of 72.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.65 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.652 | 1.883 / 40.8 | element 1 |
| 2 | 0.864 | 0.178 | air |  |
| 3 | 2.65 | 0.814 | 1.84666 / 23.8 | element 2 |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 0.088 | air | stop |
| 6 | -2.973 | 0.963 | 1.883 / 40.8 | element 3 |
| 7 | -1.152 | 0.385 | air |  |
| 8 | 11.676 | 0.389 | 1.92286 / 18.9 | element 4 |
| 9 | 1.752 | 1.46 | 1.7725 / 49.6 | element 5 |
| 10 | -3.066 | 1.103 | air |  |
| 11 | infinity | 1 | 1.5168 / 64.2 |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.192 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 72.4 deg | 1.24 | mm | 0.0248 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- The object distance (8.65 mm) is not printed; it is derived from the printed magnification -0.129
  and back focus. The F-number is the effective one.
