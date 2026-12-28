# Camera lens, 8 elements, 51.8 mm, f/1.41

- lens: US7312935B2/example-3
- source: US7312935B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.8
- f_number: 1.41
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 8 elements with spherical surfaces only. The focal length is 51.8 mm at f/1.41,
with a half field of 22.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.153 | 4.59 | 1.7808 / 49.9 | element 1 |
| 2 | -664.747 | 1.5 | air |  |
| 3 | 32.303 | 3.98 | 1.885 / 41 | element 2 |
| 4 | 55.984 | 2.11 | air |  |
| 5 | 303.165 | 5 | 1.654 / 31.5 | element 3 |
| 6 | 21.855 | 7.08 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.23 | 1.5912 / 31.7 | element 4 |
| 10 | -471.686 | 6.09 | air |  |
| 11 | -20.113 | 1.97 | 1.8594 / 26.2 | element 5 |
| 12 | -506.924 | 5.83 | 1.78 / 50 | element 6 |
| 13 | -31.008 | 0.15 | air |  |
| 14 | -147.555 | 4.14 | 1.885 / 41 | element 7 |
| 15 | -34.876 | 0.15 | air |  |
| 16 | 99.367 | 2.93 | 1.78 / 50 | element 8 |
| 17 | -397.5776 | 37.505801 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.8 | mm | 0.207 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
