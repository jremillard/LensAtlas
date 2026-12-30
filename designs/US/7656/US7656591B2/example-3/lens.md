# Camera lens, 8 elements, 41.2 mm, f/2.89

- lens: US7656591B2/example-3
- source: US7656591B2
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.2
- f_number: 2.89
- half_field_deg: 36
- magnification: -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus lens system and image-taking device".
It has 8 elements with spherical surfaces only. The focal length is 41.2 mm at f/2.89, with a half
field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 73.9129 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.878 | 2.5 | 1.7725 / 49.61 | element 1 |
| 2 | 26.109 | 6.5 | air |  |
| 3 | 137.175 | 3.8 | 1.75692 / 31.59 | element 2 |
| 4 | 1000 | 1.01 | air |  |
| 5 | 85.239 | 2 | 1.49782 / 82.56 | element 3 |
| 6 | 24.833 | 17 | air |  |
| 7 | 51.763 | 5 | 1.816 / 46.63 | element 4 |
| 8 | 149.355 | 7.01 | air |  |
| 9 | 74.6 | 5 | 1.72916 / 54.66 | element 5 |
| 10 | -50.076 | 3 | air |  |
| 11 | infinity | 4 | air | stop |
| 12 | -30.599 | 9.3 | 1.72825 / 28.46 | element 6 |
| 13 | 63.406 | 2 | air |  |
| 14 | -143.413 | 3.5 | 1.603 / 65.47 | element 7 |
| 15 | -28.542 | 0.1 | air |  |
| 16 | -465.372 | 3.5 | 1.7725 / 49.61 | element 8 |
| 17 | -53.935 | 76.5974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.2 | mm | 0.165 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.5, like the distance of the image.
- The space after surface 4, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
