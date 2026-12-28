# Camera lens, 8 elements, 51.8 mm, f/1.41

- lens: US7312935B2/example-2
- source: US7312935B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.969 | 4.76 | 1.7951 / 48.3 | element 1 |
| 2 | -2707.826 | 1.37 | air |  |
| 3 | 31.136 | 3.6 | 1.885 / 41 | element 2 |
| 4 | 53.389 | 1.76 | air |  |
| 5 | 171.615 | 4.3 | 1.6636 / 30.8 | element 3 |
| 6 | 18.045 | 1 | 1.5912 / 31.7 | element 4 |
| 7 | 20.535 | 7.32 | air |  |
| 8 | infinity | 8.09 | air | stop |
| 9 | -18.791 | 2.56 | 1.861 / 26.8 | element 5 |
| 10 | -355.861 | 4.97 | 1.7368 / 52 | element 6 |
| 11 | -28.736 | 0.15 | air |  |
| 12 | -146.911 | 4.43 | 1.8815 / 41.2 | element 7 |
| 13 | -32.915 | 0.15 | air |  |
| 14 | 100.019 | 3.19 | 1.78 / 50 | element 8 |
| 15 | -296.6298 | 37.50668 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.8 | mm | 0.207 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
