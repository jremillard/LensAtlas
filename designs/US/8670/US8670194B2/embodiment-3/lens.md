# Camera lens, 7 elements, 14.55 mm, f/2.58

- lens: US8670194B2/embodiment-3
- source: US8670194B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.55
- f_number: 2.58
- half_field_deg: 37.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 7 elements and 5 aspheric surfaces. The
focal length is 14.55 mm at f/2.58, with a half field of 37.14 degrees.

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
- Half field: 37.1364 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -303.9249 | 0.7 | 1.58332 / 59.1 | element 1, asphere |
| 2 | 12.886 | 2.3494 | air | asphere |
| 3 | 21.6731 | 1.4707 | 1.90366 / 31.3 | element 2 |
| 4 | -106.2927 | 1.3518 | air |  |
| 5 | infinity | 3.4635 | air | stop |
| 6 | infinity | 1.7437 | air |  |
| 7 | -5.5674 | 0.5 | 1.75211 / 25 | element 3 |
| 8 | -48.0086 | 0.01 | 1.56732 / 42.8 | element 4 |
| 9 | -48.0086 | 2.8178 | 1.8042 / 46.5 | element 5 |
| 10 | -8.6014 | 0.2 | air |  |
| 11 | 35.4273 | 4.3 | 1.66547 / 55.2 | element 6, asphere |
| 12 | -10.8174 | 1.6 | air | asphere |
| 13 | 244.8346 | 0.8 | 1.684 / 31.3 | element 7 |
| 14 | 30.3014 | 15.872619 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.18E-05 | -6.56E-06 | 2.59E-07 | -5.38E-09 | 4.54E-11 |
| 2 | 0 | 3.56E-05 | -1.33E-05 | 6.63E-07 | -1.85E-08 | 2.11E-10 |
| 11 | 0 | -2.67E-05 | -5.47E-07 | 1.31E-08 | -7.08E-11 | 0 |
| 12 | 0 | 2.16E-04 | -3.18E-06 | 7.85E-08 | -8.44E-10 | 4.55E-12 |
| 14 | 0 | -7.15E-05 | 3.59E-06 | -7.29E-08 | 7.96E-10 | -3.52E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.5502 | mm | 0.0582 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.8727 | mm | 0.0635 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.1364 deg | 10 | mm | 0.2 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
