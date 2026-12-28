# Camera lens, 9 elements, 1 mm, f/2.08

- lens: US9110231B2/embodiment-4
- source: US9110231B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.08
- half_field_deg: 43.72
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 mm at f/2.08, with a half field of 43.72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.7166 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2916 | 0.0601 | 1.8042 / 46.5 | element 1 |
| 2 | 0.6034 | 0.4072 | air |  |
| 3 | -19.3282 | 0.0515 | 1.525 / 70.3 | element 2, asphere |
| 4 | 1.6386 | 0.2471 | air |  |
| 5 | 1.6411 | 0.1279 | 2.001 / 29.1 | element 3 |
| 6 | -5.4728 | 0.1705 | air |  |
| 7 | -1.6813 | 0.0515 | 1.72825 / 28.3 | element 4 |
| 8 | 0.8573 | 0.254 | 1.8042 / 46.5 | element 5 |
| 9 | -1.2649 | 0.0799 | air |  |
| 10 | infinity | 0.3129 | air | stop |
| 11 | -1.1666 | 0.0472 | 1.88661 / 35 | element 6, asphere |
| 12 | -5.6524 | 0.076 | air |  |
| 13 | -1.5454 | 0.0976 | 1.8042 / 46.5 | element 7 |
| 14 | -0.827 | 0.0043 | air |  |
| 15 | -4.9486 | 0.2577 | 1.59349 / 67 | element 8 |
| 16 | -0.6796 | 0.0649 | air |  |
| 17 | -2.1982 | 0.0515 | 1.75211 / 25 | element 9 |
| 18 | 12.1236 | 1.286368 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.02183E-03 | 1.64274E-01 | -9.88142E-01 | 3.35704E+00 | -4.45227E+00 |
| 11 | 0 | -1.07672E+00 | 7.93832E-01 | -4.29162E+01 | 2.7461E+02 | -9.74823E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.28635 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.7166 deg | 0.859 | mm | 0.0172 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
