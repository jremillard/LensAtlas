# Camera lens, 8 elements, 82.01 mm, f/2.05

- lens: US12831104B2/example-8
- source: US12831104B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.01
- f_number: 2.05
- half_field_deg: 16.38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 8 elements with spherical surfaces only. The focal length
is 82.01 mm at f/2.05, with a half field of 16.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.3765 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.76 | 5.102 | 1.755 / 52.32 | element 1 |
| 2 | 207.7589 | 0.1 | air |  |
| 3 | 43.397 | 4.415 | 1.618 / 63.33 | element 2 |
| 4 | 120.3692 | 0.1 | air |  |
| 5 | 35.5101 | 6.189 | 1.5928 / 68.62 | element 3 |
| 6 | -216.6911 | 2.098 | 1.9053 / 35.04 | element 4 |
| 7 | 28.2895 | 5.24 | air |  |
| 8 | infinity | 1.985 | air | stop |
| 9 | 5405.8128 | 1 | 1.4875 / 70.23 | element 5 |
| 10 | 35.3627 | 16.324 | air |  |
| 11 | 41.256 | 9 | 1.5174 / 52.43 | element 6 |
| 12 | -51.983 | 10.523 | air |  |
| 13 | 98.4043 | 2.467 | 1.859 / 22.73 | element 7 |
| 14 | 222.898 | 5.552 | air |  |
| 15 | -31.6093 | 3 | 1.8502 / 30.05 | element 8 |
| 16 | -173.6461 | 14 | air |  |
| 17 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 18 | infinity | 1.335328 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.01 | mm | 0.328 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.3765 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 24.6064): the printed height may be that of the image sensor,
  or a rounded field angle.
