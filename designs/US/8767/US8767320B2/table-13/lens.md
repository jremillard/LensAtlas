# Wide-angle lens, 5 elements, 1.322 mm, f/11.1

- lens: US8767320B2/table-13
- source: US8767320B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.322
- f_number: 11.1
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Hoya Corporation from the patent "Endoscope optical system and endoscope". It
has 5 elements with spherical surfaces only. The focal length is 1.322 mm at f/11.1, with a half
field of 69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 20.1 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.687 | 1.883 / 40.8 | element 1 |
| 2 | 1.071 | 0.21 | air |  |
| 3 | 1.947 | 0.981 | 1.84666 / 23.8 | element 2 |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 0.095 | air | stop |
| 6 | -1.397 | 0.846 | 1.883 / 40.8 | element 3 |
| 7 | -1.007 | 0.354 | air |  |
| 8 | -5.635 | 0.317 | 1.92286 / 18.9 | element 4 |
| 9 | 2.355 | 1.586 | 1.883 / 40.8 | element 5 |
| 10 | -2.347 | 1.47 | air |  |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.322 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 69.0 deg | 1.31 | mm | 0.0262 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- The object distance (20.1 mm) is not printed; it is derived from the printed magnification -0.064
  and back focus. The F-number is the effective one.
