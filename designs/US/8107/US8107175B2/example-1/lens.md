# Camera lens, 5 elements, 18.683 mm, f/2.85

- lens: US8107175B2/example-1
- source: US8107175B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.683
- f_number: 2.85
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, optical apparatus, and method
for manufacturing wide-angle lens". It has 5 elements and 2 aspheric surfaces. The focal length is
18.683 mm at f/2.85, with a half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.7067 | 1.6 | 1.58913 / 61.25 | element 1 |
| 2 | 8.4253 | 14.496 | air | asphere |
| 3 | 16.0573 | 3.2 | 1.788 / 47.38 | element 2 |
| 4 | -189.5564 | 3.9592 | air |  |
| 5 | infinity | 2.7 | air | stop |
| 6 | -42.2574 | 1 | 1.69895 / 30.13 | element 3 |
| 7 | 10.8055 | 3.5 | 1.58913 / 61.25 | element 4 |
| 8 | -20.3635 | 6.84196 | air | asphere |
| 9 | 81.0967 | 1.93 | 1.6968 / 55.53 | element 5 |
| 10 | -597.7365 | 18.941985 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.1694 | 1.752E-04 | 7.9752E-07 | -2.3559E-09 | 7.4256E-11 |
| 8 | 0 | 1.0067E-04 | 8.2468E-07 | -1.293E-08 | 4.4456E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.68255 | mm | 0.0747 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.94212 | mm | 0.0758 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.9 deg | 14.75 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
