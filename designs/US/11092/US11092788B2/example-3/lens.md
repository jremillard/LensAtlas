# Camera lens, 10 elements, 16.43 mm, f/1.84

- lens: US11092788B2/example-3
- source: US11092788B2
- example: Example 3, TABLE-US-00008 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.43
- f_number: 1.84
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 16.43 mm at f/1.84, with a half field
of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.1623 | 1.81 | 1.85151 / 40.73 | element 1 |
| 2 | 15.45359 | 4.3 | air |  |
| 3 | infinity | 1 | 1.48749 / 70.42 | element 2 |
| 4 | 19.96225 | 3.31 | air |  |
| 5 | infinity | 5.77 | 1.90366 / 31.42 | element 3 |
| 6 | -41.01353 | 3.3 | air |  |
| 7 | 29.60975 | 9.58 | 1.713 / 53.87 | element 4 |
| 8 | -29.60975 | 0.24 | air |  |
| 9 | infinity | 1 | 1.62589 / 35.71 | element 5 |
| 10 | 33.39281 | 7.69 | air |  |
| 11 | infinity | 5.2 | air | stop |
| 12 | -12.32758 | 1 | 1.69895 / 30.05 | element 6 |
| 13 | infinity | 0.56 | air |  |
| 14 | -43.45462 | 4.57 | 1.80401 / 46.57 | element 7 |
| 15 | -17.7358 | 0.58 | air |  |
| 16 | 164.25602 | 1.24 | 1.84667 / 23.79 | element 8 |
| 17 | 29.279 | 4.5 | 1.618 / 63.4 | element 9 |
| 18 | -29.279 | 1.04 | air |  |
| 19 | 46.98786 | 4.46 | 1.80401 / 46.57 | element 10 |
| 20 | -75.82447 | 10 | air |  |
| 21 | infinity | 1 | 1.5168 / 64.2 |  |
| 22 | infinity | 11.205 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.43 | mm | 0.0657 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.865 | mm | 0.0875 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.0 deg | 9.2 | mm | 0.184 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
