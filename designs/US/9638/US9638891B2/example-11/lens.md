# Camera lens, 8 elements, 16.01 mm, f/2

- lens: US9638891B2/example-11
- source: US9638891B2
- example: Example 11, TABLE-US-00021 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.01
- f_number: 2
- half_field_deg: 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 16.01 mm at f/2, with a half field of
13.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.99034 | 2.889 | 1.51633 / 64.14 | element 1 |
| 2 | -70.40163 | 0.1 | air |  |
| 3 | 9.10129 | 2.887 | 1.48749 / 70.24 | element 2 |
| 4 | 5.57591 | 4.987 | air |  |
| 5 | -7.86608 | 1.641 | 1.52249 / 59.83 | element 3 |
| 6 | 16.37244 | 0.684 | air |  |
| 7 | -39.08281 | 2.149 | 1.7725 / 49.6 | element 4 |
| 8 | -11.27359 | 1.5 | air |  |
| 9 | infinity | 2.039 | air | stop |
| 10 | -169.96861 | 3.168 | 1.618 / 63.33 | element 5 |
| 11 | -7.29744 | 3.556 | 1.84666 / 23.78 | element 6 |
| 12 | -10.95722 | 0.1 | air |  |
| 13 | 17.59721 | 0.989 | 1.72825 / 28.46 | element 7 |
| 14 | 10.45205 | 3.045 | 1.48749 / 70.24 | element 8 |
| 15 | -93.42985 | 5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 10.794 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.01 | mm | 0.064 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
