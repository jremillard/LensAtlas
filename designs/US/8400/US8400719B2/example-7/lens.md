# Camera lens, 8 elements, 17.294 mm, f/1.83

- lens: US8400719B2/example-7
- source: US8400719B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.294
- f_number: 1.83
- half_field_deg: 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 8 elements and one aspheric surface. The focal length is 17.294 mm at
f/1.83, with a half field of 32.51 degrees.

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
- Half field: 32.5142 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.6645 | 3.4119 | 1.883 / 40.8 | element 1 |
| 2 | 95.596 | 0.2 | 1.56732 / 42.8 | element 2 |
| 3 | 95.596 | 1 | 1.51226 / 57.6 | element 3 |
| 4 | 8.4264 | 4.9987 | air |  |
| 5 | infinity | 4.2257 | air | stop |
| 6 | -6.5243 | 0.7 | 1.84065 / 23.9 | element 4 |
| 7 | -368.5524 | 0.01 | 1.56732 / 42.8 | element 5 |
| 8 | -368.5524 | 2.683 | 1.883 / 40.8 | element 6 |
| 9 | -9.8388 | 0.2 | air |  |
| 10 | infinity | 0.01 | air |  |
| 11 | 96.0534 | 2.546 | 1.72916 / 54.7 | element 7 |
| 12 | -20.5608 | 1.2863 | air | asphere |
| 13 | -34.1886 | 2.8858 | 1.72916 / 54.7 | element 8 |
| 14 | -14.9795 | 17.354986 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 6.9852E-05 | 1.77801E-07 | -5.03014E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.294 | mm | 0.0692 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.35485 | mm | 0.0694 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.5142 deg | 10.1 | mm | 0.202 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
