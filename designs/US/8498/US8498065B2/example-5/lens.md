# Camera lens, 8 elements, 51.61 mm, f/1.45

- lens: US8498065B2/example-5
- source: US8498065B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.61
- f_number: 1.45
- half_field_deg: 23.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system and optical apparatus". It has 8
elements with spherical surfaces only. The focal length is 51.61 mm at f/1.45, with a half field of
23.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.13 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.5707 | 4.6 | 1.834807 / 42.71 | element 1 |
| 2 | 1079.5273 | 0.1 | air |  |
| 3 | 27.8402 | 4.5 | 1.90366 / 31.31 | element 2 |
| 4 | 48.9187 | 2 | air |  |
| 5 | 83.6288 | 1.6 | 1.805181 / 25.42 | element 3 |
| 6 | 20.602 | 9.5 | air |  |
| 7 | infinity | 7.7 | air | stop |
| 8 | -19.6349 | 1.8 | 1.84666 / 23.78 | element 4 |
| 9 | -36.0084 | 6 | 1.754999 / 52.32 | element 5 |
| 10 | -28.9194 | 0.2 | air |  |
| 11 | -100.0147 | 4.5 | 1.834807 / 42.71 | element 6 |
| 12 | -35.2169 | 0.1 | air |  |
| 13 | 140.8843 | 5 | 2.0033 / 28.27 | element 7 |
| 14 | -49.8565 | 1.5 | 1.92286 / 18.9 | element 8 |
| 15 | -391.9566 | 38.26443 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.61 | mm | 0.206 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.2645 | mm | 0.153 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.13 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
