# Wide-angle lens, 5 elements, 1.239 mm, f/4.8

- lens: US8767320B2/table-11
- source: US8767320B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.239
- f_number: 4.8
- half_field_deg: 70.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Hoya Corporation from the patent "Endoscope optical system and endoscope". It
has 5 elements with spherical surfaces only. The focal length is 1.239 mm at f/4.8, with a half
field of 70.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 18.3 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.65 | 1.883 / 40.8 | element 1 |
| 2 | 0.937 | 0.196 | air |  |
| 3 | 2.301 | 0.764 | 1.84666 / 23.8 | element 2 |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 0.09 | air | stop |
| 6 | -3.72 | 1.407 | 1.883 / 40.8 | element 3 |
| 7 | -1.48 | 0.05 | air |  |
| 8 | -75.371 | 0.903 | 1.7725 / 49.6 | element 4 |
| 9 | -1.206 | 0.3 | 1.92286 / 18.9 | element 5 |
| 10 | -2.534 | 1.708 | air |  |
| 11 | infinity | 1 | 1.5168 / 64.2 |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.239 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.3 deg | 1.25 | mm | 0.025 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- The object distance (18.3 mm) is not printed; it is derived from the printed magnification -0.065
  and back focus. The F-number is the effective one.
