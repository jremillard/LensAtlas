# Camera lens, 9 elements, 16.707 mm, f/1.76

- lens: US8400719B2/example-5
- source: US8400719B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.707
- f_number: 1.76
- half_field_deg: 33.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 9 elements and 3 aspheric surfaces. The focal length is 16.707 mm at
f/1.76, with a half field of 33.54 degrees.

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
- Half field: 33.5429 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.6444 | 2.7704 | 1.72916 / 54.7 | element 1 |
| 2 | 40.8874 | 0.2 | air | asphere |
| 3 | 19.5488 | 1 | 1.48749 / 70.4 | element 2 |
| 4 | 7.9918 | 5.4548 | air |  |
| 5 | infinity | 3.5359 | air | stop |
| 6 | -7.703 | 0.7 | 1.61841 / 35.6 | element 3 |
| 7 | 16.9698 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 16.9698 | 3.7583 | 1.883 / 40.8 | element 5 |
| 9 | -14.8997 | 0.2 | air |  |
| 10 | 41.5813 | 3.4616 | 1.883 / 40.8 | element 6 |
| 11 | -14.0175 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | -14.0175 | 0.7 | 1.78186 / 25.7 | element 8 |
| 13 | 37.4426 | 0.2 | air |  |
| 14 | 41.6986 | 2.5 | 1.79656 / 46.9 | element 9, asphere |
| 15 | -26.1476 | 16.496013 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 9.48672E-06 | -1.25461E-07 | 5.5488E-10 |
| 14 | 0 | 5.69581E-05 | 4.22989E-07 | 1.28103E-08 |
| 15 | -1.64452 | 1.26186E-04 | 4.12313E-07 | 2.08508E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.7073 | mm | 0.0668 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.49601 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.5429 deg | 10.2 | mm | 0.204 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
