# Wide-angle lens, 5 elements, 1.367 mm, f/5.6

- lens: US8767320B2/table-3
- source: US8767320B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.367
- f_number: 5.6
- half_field_deg: 60.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Hoya Corporation from the patent "Endoscope optical system and endoscope". It
has 5 elements with spherical surfaces only. The focal length is 1.367 mm at f/5.6, with a half
field of 60.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 17.2 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.968 | 0.757 | 1.883 / 40.8 | element 1 |
| 2 | 0.975 | 0.303 | air |  |
| 3 | 4.838 | 0.977 | 1.84666 / 23.8 | element 2 |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 0.105 | air | stop |
| 6 | -2.354 | 1.072 | 1.883 / 40.8 | element 3 |
| 7 | -1.29 | 0.621 | air |  |
| 8 | 15.582 | 0.466 | 1.92286 / 18.9 | element 4 |
| 9 | 2.14 | 1.503 | 1.7725 / 49.6 | element 5 |
| 10 | -3.338 | 1.71 | air |  |
| 11 | infinity | 1 | 1.5168 / 64.2 |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.367 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.9 deg | 1.32 | mm | 0.0264 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- The object distance (17.2 mm) is not printed; it is derived from the printed magnification -0.077
  and back focus. The F-number is the effective one.
