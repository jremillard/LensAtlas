# Wide-angle lens, 4 elements, 1 mm, f/5.02

- lens: US7085064B2/data-4
- source: US7085064B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.02
- half_field_deg: 58.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Corporation from the patent "Object lens and endoscope using it". It
has 4 elements with spherical surfaces only. The focal length is 1 mm at f/5.02, with a half field
of 58.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 9.3606 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.208 | 1.7682 / 71.79 | element 1 |
| 2 | 0.7696 | 0.3432 | air |  |
| 3 | infinity | 0.1352 | air |  |
| 4 | infinity | 0.416 | 1.52287 / 59.89 |  |
| 5 | infinity | 0.0416 | air |  |
| 6 | 1.765 | 0.7072 | 1.84666 / 23.78 | element 2 |
| 7 | infinity | 0.104 | air |  |
| 8 | infinity | 0.0312 | air | stop |
| 9 | infinity | 0.5512 | 1.72916 / 54.68 | element 3 |
| 10 | -1.324 | 0.0208 | air |  |
| 11 | infinity | 0.0312 | air |  |
| 12 | infinity | 1.0401 | 1.494 / 75 |  |
| 13 | infinity | 0.624 | air |  |
| 14 | infinity | 0.0312 | air |  |
| 15 | 6.3007 | 0.7072 | 1.883 / 40.76 | element 4 |
| 16 | infinity | 0.0104 | 1.56384 / 60.7 |  |
| 17 | infinity | 0.416 | 1.511 / 64.14 |  |
| 18 | infinity | 0.0088 | 1.56384 / 60.7 |  |
| 19 | infinity | 0 | air |  |
| 20 | infinity | 0.0674 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.002 | mm | 0.00802 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.085 | mm | 0.0167 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.35 deg | 0.927 | mm | 0.0185 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Corrected:** the calculated image distance was -0.035197 here. The narrow beam on the axis meets at 0.0674;
  two separate calculations agree on this.
