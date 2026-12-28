# Camera lens, 9 elements, 19.999 mm, f/1.76

- lens: US8400719B2/example-4
- source: US8400719B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.999
- f_number: 1.76
- half_field_deg: 28.87
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 9 elements and 3 aspheric surfaces. The focal length is 19.999 mm at
f/1.76, with a half field of 28.87 degrees.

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
- Half field: 28.8697 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.9051 | 3.0221 | 1.89635 / 34.1 | element 1 |
| 2 | -67.5303 | 0.6223 | air |  |
| 3 | -31.7505 | 1 | 1.57678 / 41.1 | element 2 |
| 4 | 28.626 | 3.0945 | air | asphere |
| 5 | infinity | 3.6491 | air | stop |
| 6 | -8.3175 | 0.7 | 1.75447 / 26.7 | element 3 |
| 7 | 17.5463 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 17.5463 | 2.4762 | 1.883 / 40.8 | element 5 |
| 9 | -28.6211 | 0.2 | air |  |
| 10 | 20.6426 | 3.7947 | 1.883 / 40.8 | element 6 |
| 11 | -16.5953 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | -16.5953 | 0.7 | 1.62169 / 35.3 | element 8 |
| 13 | 16.6287 | 0.9646 | air |  |
| 14 | 21.4792 | 2.999 | 1.883 / 40.8 | element 9, asphere |
| 15 | -36.4117 | 16.76415 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -8.40576E-05 | -1.19409E-06 | 0 |
| 14 | 0 | 5.76001E-06 | 2.37507E-07 | 3.2813E-09 |
| 15 | -1 | 1.10937E-04 | 3.0943E-07 | 6.968E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.9991 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.76425 | mm | 0.0671 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.8697 deg | 10.5 | mm | 0.21 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
