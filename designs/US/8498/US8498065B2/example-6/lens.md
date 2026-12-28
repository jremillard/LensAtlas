# Camera lens, 7 elements, 51.6 mm, f/2.1

- lens: US8498065B2/example-6
- source: US8498065B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 2.1
- half_field_deg: 25.28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system and optical apparatus". It has 7
elements with spherical surfaces only. The focal length is 51.6 mm at f/2.1, with a half field of
25.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.28 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.0799 | 4 | 1.799516 / 42.22 | element 1 |
| 2 | 153.5021 | 1 | air |  |
| 3 | 25.0934 | 2 | 1.834807 / 42.71 | element 2 |
| 4 | 16.6855 | 7 | air |  |
| 5 | 17.7942 | 2.5 | 2.0196 / 21.45 | element 3 |
| 6 | 17.436 | 8 | air |  |
| 7 | infinity | 9 | air | stop |
| 8 | -20.1623 | 1.5 | 1.86074 / 23.06 | element 4 |
| 9 | -141.047 | 8 | 1.754999 / 52.32 | element 5 |
| 10 | -24.1458 | 1 | air |  |
| 11 | -82.3047 | 4.5 | 1.834807 / 42.71 | element 6 |
| 12 | -39.2143 | 0.5 | air |  |
| 13 | 187.0181 | 3.5 | 1.804 / 46.57 | element 7 |
| 14 | -161.9377 | 55.968895 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55.969 | mm | 0.224 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.28 deg | 24 | mm | 0.48 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
