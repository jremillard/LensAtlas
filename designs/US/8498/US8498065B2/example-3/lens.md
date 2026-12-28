# Camera lens, 7 elements, 51.61 mm, f/1.45

- lens: US8498065B2/example-3
- source: US8498065B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.61
- f_number: 1.45
- half_field_deg: 23.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system and optical apparatus". It has 7
elements with spherical surfaces only. The focal length is 51.61 mm at f/1.45, with a half field of
23.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.14 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.1431 | 4.8 | 1.882997 / 40.76 | element 1 |
| 2 | 389.5756 | 0.3 | air |  |
| 3 | 26.8932 | 4.5 | 2.00069 / 25.46 | element 2 |
| 4 | 44.9 | 2.2 | air |  |
| 5 | 57.4287 | 2 | 1.92286 / 20.5 | element 3 |
| 6 | 19.2263 | 8 | air |  |
| 7 | infinity | 7.8 | air | stop |
| 8 | -18.6558 | 1.8 | 1.805181 / 25.42 | element 4 |
| 9 | -114.6796 | 6 | 1.788001 / 47.37 | element 5 |
| 10 | -30.1134 | 0.3 | air |  |
| 11 | -114.9741 | 6 | 1.834807 / 42.71 | element 6 |
| 12 | -34.5098 | 0.1 | air |  |
| 13 | 126.4714 | 3.2 | 1.804 / 46.57 | element 7 |
| 14 | -161.9377 | 38.478266 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.61 | mm | 0.206 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.4783 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.14 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
