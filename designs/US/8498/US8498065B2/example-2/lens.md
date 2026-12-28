# Camera lens, 7 elements, 51.61 mm, f/1.45

- lens: US8498065B2/example-2
- source: US8498065B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.61
- f_number: 1.45
- half_field_deg: 23.07
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system and optical apparatus". It has 7
elements with spherical surfaces only. The focal length is 51.61 mm at f/1.45, with a half field of
23.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.07 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.2387 | 6 | 1.834807 / 42.71 | element 1 |
| 2 | 565.2751 | 0.1 | air |  |
| 3 | 28.1185 | 4.4 | 2.00069 / 25.46 | element 2 |
| 4 | 45.6886 | 1.5 | air |  |
| 5 | 78.8809 | 2 | 1.86074 / 23.06 | element 3 |
| 6 | 19.8082 | 9.3 | air |  |
| 7 | infinity | 7.7 | air | stop |
| 8 | -19.2024 | 1.8 | 1.805181 / 25.42 | element 4 |
| 9 | -125.5269 | 6 | 1.788001 / 47.37 | element 5 |
| 10 | -29.9331 | 0.2 | air |  |
| 11 | -92.9638 | 5.5 | 1.834807 / 42.71 | element 6 |
| 12 | -33.8967 | 0.1 | air |  |
| 13 | 112.4183 | 3.3 | 1.772499 / 49.6 | element 7 |
| 14 | -161.9377 | 38.487429 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.61 | mm | 0.206 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.4874 | mm | 0.154 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.07 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
