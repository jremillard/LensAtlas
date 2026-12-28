# Camera lens, 9 elements, 51.6 mm, f/1.25

- lens: US8498065B2/example-7
- source: US8498065B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.25
- half_field_deg: 23.29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system and optical apparatus". It has 9
elements with spherical surfaces only. The focal length is 51.6 mm at f/1.25, with a half field of
23.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.4768 | 5 | 1.804 / 46.57 | element 1 |
| 2 | -2838.8241 | 0.3 | air |  |
| 3 | 33.1597 | 7 | 1.9503 / 29.42 | element 2 |
| 4 | 60.4403 | 1.4 | air |  |
| 5 | 95.328 | 2 | 1.761821 / 26.52 | element 3 |
| 6 | 23.0471 | 11.3 | air |  |
| 7 | infinity | 7 | air | stop |
| 8 | -26.4313 | 1.6 | 1.805181 / 25.42 | element 4 |
| 9 | -125.7273 | 4.6 | 1.804 / 46.57 | element 5 |
| 10 | -32.7268 | 2.7 | air |  |
| 11 | -23.4449 | 1.7 | 1.805181 / 25.42 | element 6 |
| 12 | -64.8415 | 5 | 1.882997 / 40.76 | element 7 |
| 13 | -31.7094 | 0.1 | air |  |
| 14 | -187.549 | 4.2 | 1.882997 / 40.76 | element 8 |
| 15 | -47.396 | 0.1 | air |  |
| 16 | 79.1117 | 3.8 | 1.804 / 46.57 | element 9 |
| 17 | -1019.1299 | 37.979445 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.9796 | mm | 0.152 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.29 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
