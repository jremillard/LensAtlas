# Camera lens, 9 elements, 40 mm, f/2.86

- lens: US8395849B2/table-6
- source: US8395849B2
- example: Table 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 2.86
- half_field_deg: 20.62
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped with
imaging lens and method for manufacturing imaging lens". It has 9 elements with spherical surfaces
only. The focal length is 40 mm at f/2.86, with a half field of 20.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.62 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.4826 | 1.85 | 1.744 / 44.79 | element 1 |
| 2 | 13.5172 | 3.35 | 1.78472 / 25.68 | element 2 |
| 3 | 13.7673 | 12.5 | air |  |
| 4 | 37.3029 | 6.1 | 1.7725 / 49.6 | element 3 |
| 5 | -17.7447 | 1.5 | 1.54814 / 45.78 | element 4 |
| 6 | 2349.4438 | 2.5 | air |  |
| 7 | infinity | 7.2 | air | stop |
| 8 | -24.6368 | 1.4 | 1.74077 / 27.79 | element 5 |
| 9 | 49.4961 | 1.7 | air |  |
| 10 | -44.0723 | 3.3 | 1.6516 / 58.55 | element 6 |
| 11 | -21.6733 | 0.24 | air |  |
| 12 | 56.9313 | 3.9 | 1.741 / 52.64 | element 7 |
| 13 | -36.289 | 1.2 | air |  |
| 14 | -331.4266 | 1.6 | 1.7725 / 49.6 | element 8 |
| 15 | 39.0571 | 1 | air |  |
| 16 | 57.2603 | 3.6 | 1.54814 / 45.78 | element 9 |
| 17 | -58.836 | 39.816906 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | lens table of Table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.82 | mm | 0.159 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
