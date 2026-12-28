# Camera lens, 9 elements, 32 mm, f/1.23

- lens: US8427763B2/table-21
- source: US8427763B2
- example: Table 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32
- f_number: 1.23
- half_field_deg: 14.94
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system, optical device with lens system,
and method of manufacturing lens system". It has 9 elements with spherical surfaces only. The focal
length is 32 mm at f/1.23, with a half field of 14.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.935 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.9228 | 4.35 | 1.5924 / 68.36 | element 1 |
| 2 | 268.2548 | 0.1 | air |  |
| 3 | 24.4064 | 3.53 | 1.5924 / 68.36 | element 2 |
| 4 | 60.0552 | 0.1 | air |  |
| 5 | 19.8422 | 3.97 | 1.816 / 46.62 | element 3 |
| 6 | 20.9876 | 1.77 | air |  |
| 7 | 68.628 | 1.3 | 1.6727 / 32.1 | element 4 |
| 8 | 10.9636 | 4.16 | air |  |
| 9 | infinity | 4.76 | air | stop |
| 10 | -11.7583 | 1.3 | 1.6727 / 32.1 | element 5 |
| 11 | 70.5542 | 4.53 | 1.883 / 40.76 | element 6 |
| 12 | -19.8231 | 0.1 | air |  |
| 13 | 861.2368 | 2.91 | 1.755 / 52.32 | element 7 |
| 14 | -33.5214 | 1.2 | air |  |
| 15 | 40.311 | 4.53 | 1.883 / 40.76 | element 8 |
| 16 | -29.5297 | 1.67 | 1.76182 / 26.52 | element 9 |
| 17 | 129.4578 | 8.1721 | air |  |
| 18 | infinity | 1 | 1.5168 / 64.1 |  |
| 19 | infinity | 1.5 | air |  |
| 20 | infinity | 1.87 | 1.5168 / 64.1 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 23 | infinity | 0.511943 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.128 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.935 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
