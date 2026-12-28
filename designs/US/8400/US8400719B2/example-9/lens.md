# Camera lens, 9 elements, 14.42 mm, f/1.76

- lens: US8400719B2/example-9
- source: US8400719B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.42
- f_number: 1.76
- half_field_deg: 37.64
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Lens system, interchangeable lens apparatus,
and camera system". It has 9 elements and 2 aspheric surfaces. The focal length is 14.42 mm at
f/1.76, with a half field of 37.64 degrees.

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
- Half field: 37.6445 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.7431 | 1.8671 | 1.84666 / 23.8 | element 1 |
| 2 | 38.0901 | 0.2 | air |  |
| 3 | 21.2265 | 1 | 1.51788 / 70.1 | element 2 |
| 4 | 9.1833 | 7.6285 | air | asphere |
| 5 | infinity | 4.07 | air | stop |
| 6 | -7.7957 | 0.7 | 1.72969 / 27.8 | element 3 |
| 7 | 194.3738 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | 194.3738 | 2.7418 | 1.883 / 40.8 | element 5 |
| 9 | -11.5752 | 0.2 | air |  |
| 10 | 20.3886 | 4.5501 | 1.883 / 40.8 | element 6 |
| 11 | -14.8361 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | -14.8361 | 0.7 | 1.68612 / 30.1 | element 8 |
| 13 | 18.7385 | 1.2426 | air |  |
| 14 | 28.1224 | 2.8551 | 1.68863 / 52.9 | element 9 |
| 15 | -29.0261 | 16.219651 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.32817E-05 | 1.06455E-07 | 2.5189E-09 |
| 15 | -1 | 9.17495E-05 | 3.98302E-09 | 4.41564E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4199 | mm | 0.0577 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.21975 | mm | 0.0649 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6445 deg | 9.7 | mm | 0.194 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
