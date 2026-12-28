# Wide-angle lens, 5 elements, 1.179 mm, f/5.7

- lens: US8767320B2/table-1
- source: US8767320B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.179
- f_number: 5.7
- half_field_deg: 72.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Hoya Corporation from the patent "Endoscope optical system and endoscope". It
has 5 elements with spherical surfaces only. The focal length is 1.179 mm at f/5.7, with a half
field of 72.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 13.2 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.619 | 1.883 / 40.8 | element 1 |
| 2 | 0.682 | 0.199 | air |  |
| 3 | 1.61 | 0.724 | 1.84666 / 23.8 | element 2 |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 0.086 | air | stop |
| 6 | -3.174 | 0.769 | 1.883 / 40.8 | element 3 |
| 7 | -1.13 | 0.246 | air |  |
| 8 | 14.325 | 0.286 | 1.92286 / 18.9 | element 4 |
| 9 | 1.585 | 1.838 | 1.7725 / 49.6 | element 5 |
| 10 | -2.53 | 1.002 | air |  |
| 11 | infinity | 1 | 1.5168 / 64.2 |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.179 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 72.2 deg | 1.21 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- The object distance (13.2 mm) is not printed; it is derived from the printed magnification -0.086
  and back focus. The F-number is the effective one.
