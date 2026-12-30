# Wide-angle lens, 10 elements, 2.85 mm, f/2.25

- lens: US6181483B1/example-2
- source: US6181483B1
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.25
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens with long back
focus". It has 10 elements with spherical surfaces only. The focal length is 2.85 mm at f/2.25, with
a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.558 | 1.2 | 1.72342 / 38 | element 1 |
| 2 | 8.73 | 4.89 | air |  |
| 3 | -49.927 | 4.1 | 1.66672 / 48.3 | element 2 |
| 4 | 12.834 | 1.3 | air |  |
| 5 | 20.72 | 4 | 1.80518 / 25.4 | element 3 |
| 6 | -16.867 | 0.1 | air |  |
| 7 | 37.929 | 1 | 1.835 / 43 | element 4 |
| 8 | 7.419 | 11.34 | air |  |
| 9 | -5017.163 | 1 | 1.84666 / 23.9 | element 5 |
| 10 | -31.786 | 3.62 | air |  |
| 11 | infinity | 1.6 | air | stop |
| 12 | -31.752 | 1.23 | 1.835 / 43 | element 6 |
| 13 | 9.127 | 0.98 | air |  |
| 14 | 12.195 | 2.31 | 1.69895 / 30.1 | element 7 |
| 15 | -13.863 | 2.88 | air |  |
| 16 | 118.64 | 1 | 1.84666 / 23.9 | element 8 |
| 17 | 8.001 | 3.17 | 1.5168 / 64.2 | element 9 |
| 18 | -15.413 | 0.1 | air |  |
| 19 | 20.961 | 4.68 | 1.5168 / 64.2 | element 10 |
| 20 | -11.771 | 4.88 | air |  |
| 21 | infinity | 12.8 | 1.70154 / 41.1 |  |
| 22 | infinity | 3.55 | 1.5168 / 64.2 |  |
| 23 | infinity | -0.007711 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The printed ratio Bf/f = 5.2 fits: the way from surface 20 to the image, with the glass blocks as
  air, is 5.17 focal lengths. The image lies on the last glass face.
