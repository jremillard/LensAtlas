# Camera lens, 6 elements, 5.54 mm, f/1.59

- lens: US9817217B2/example-4
- source: US9817217B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.54
- f_number: 1.59
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system, camera device, and
portable information terminal apparatus". It has 6 elements with spherical surfaces only. The focal
length is 5.54 mm at f/1.59, with a half field of 34.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.099 | 0.8 | 1.51633 / 64.14 | element 1 |
| 2 | 6.709 | 0.89 | air |  |
| 3 | 10.603 | 1.61 | 1.92286 / 18.9 | element 2 |
| 4 | 200 | 2.58 | air |  |
| 5 | infinity | 0.91 | air | stop |
| 6 | -4.207 | 1.28 | 1.84666 / 23.78 | element 3 |
| 7 | 9.953 | 2.24 | 1.741 / 52.64 | element 4 |
| 8 | -6.141 | 0.15 | air |  |
| 9 | 27.966 | 1.92 | 1.7725 / 49.6 | element 5 |
| 10 | -12.485 | 0.15 | air |  |
| 11 | 8.631 | 2 | 1.804 / 46.58 | element 6 |
| 12 | 18.321 | 1 | air |  |
| 13 | infinity | 0.3 | 1.54437 / 70.71 |  |
| 14 | infinity | 4.8 | air |  |
| 15 | infinity | 0.4 | 1.5068 / 46.07 |  |
| 16 | infinity | 0.996803 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.54 | mm | 0.0222 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
