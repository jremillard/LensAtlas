# Camera lens, 7 elements, 51.62 mm, f/1.44

- lens: US8498065B2/example-8
- source: US8498065B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.62
- f_number: 1.44
- half_field_deg: 23.19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system and optical apparatus". It has 7
elements with spherical surfaces only. The focal length is 51.62 mm at f/1.44, with a half field of
23.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.19 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.9292 | 5.2 | 1.834807 / 42.71 | element 1 |
| 2 | 250.9282 | 0.1 | air |  |
| 3 | 25.5456 | 4.5 | 2.0033 / 28.27 | element 2 |
| 4 | 37.7633 | 1.8 | air |  |
| 5 | 40.4696 | 2 | 1.80809 / 22.79 | element 3 |
| 6 | 17.5981 | 9.3 | air |  |
| 7 | infinity | 7.7 | air | stop |
| 8 | -17.8081 | 1.8 | 1.84666 / 23.78 | element 4 |
| 9 | -205.7528 | 6 | 1.788001 / 47.37 | element 5 |
| 10 | -27.6209 | 0.2 | air |  |
| 11 | -110.8983 | 5.5 | 1.804 / 46.57 | element 6 |
| 12 | -31.7495 | 0.1 | air |  |
| 13 | 136.7328 | 3 | 2.0033 / 28.27 | element 7 |
| 14 | -375.0666 | 38.930277 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.62 | mm | 0.206 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.9302 | mm | 0.156 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.19 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
