# Camera lens, 9 elements, 17.487 mm, f/1.75

- lens: US8400719B2/example-1
- source: US8400719B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.487
- f_number: 1.75
- half_field_deg: 32.34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 9 elements and 2 aspheric surfaces. The focal length is 17.487 mm at
f/1.75, with a half field of 32.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3373 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.6162 | 2.8362 | 1.89292 / 35.6 | element 1 |
| 2 | 49.6952 | 0.2 | air |  |
| 3 | 31.0175 | 1 | 1.51788 / 70.1 | element 2 |
| 4 | 11.9874 | 11.1817 | air | asphere |
| 5 | infinity | 4.07 | air | stop |
| 6 | -9.3974 | 0.7 | 1.7425 / 27.2 | element 3 |
| 7 | 26.3466 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 26.3466 | 3.9978 | 1.883 / 40.8 | element 5 |
| 9 | -14.5614 | 0.2 | air |  |
| 10 | 18.4459 | 5.1648 | 1.883 / 40.8 | element 6 |
| 11 | -23.9699 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | -23.9699 | 0.7 | 1.64642 / 33 | element 8 |
| 13 | 15.6995 | 1.1904 | air |  |
| 14 | 25.1946 | 2.513 | 1.68863 / 52.9 | element 9 |
| 15 | -63.4953 | 16.22238 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 7.34318E-06 | 5.8704E-08 | 0 |
| 15 | -1 | 8.97198E-05 | 1.9408E-08 | 4.82039E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.4874 | mm | 0.0699 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.22225 | mm | 0.0649 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.3373 deg | 10.3 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
