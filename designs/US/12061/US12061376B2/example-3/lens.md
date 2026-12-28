# Camera lens, 13 elements, 49 mm, f/1.47

- lens: US12061376B2/example-3
- source: US12061376B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49
- f_number: 1.47
- half_field_deg: 25.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, and image capture device and camera system using the imaging optical system". It has
13 elements and 4 aspheric surfaces. The focal length is 49 mm at f/1.47, with a half field of 25.69
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.6892 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.0605 | 9.2236 | 1.92286 / 20.9 | element 1 |
| 2 | 485.5991 | 3.5225 | air |  |
| 3 | -5608.8306 | 1.5 | 1.5168 / 64.2 | element 2 |
| 4 | 24.4639 | 16.1084 | air |  |
| 5 | -42.3161 | 1.5 | 1.58144 / 40.9 | element 3 |
| 6 | 200.323 | 3.6265 | air |  |
| 7 | 249.4497 | 9 | 1.80755 / 40.9 | element 4, asphere |
| 8 | -75.216 | 0.2 | air | asphere |
| 9 | 81.9815 | 10.7154 | 1.59282 / 68.6 | element 5 |
| 10 | -53.4384 | 0.3 | air |  |
| 11 | 114.347 | 7.7332 | 1.59282 / 68.6 | element 6 |
| 12 | -52.0541 | 1.51 | 1.85478 / 24.8 | element 7 |
| 13 | 41.4126 | 6.6853 | air |  |
| 14 | 65.4872 | 10.0635 | 1.8042 / 46.5 | element 8 |
| 15 | -53.8185 | 1 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 64.1418 | 1.4 | 1.71736 / 29.5 | element 9 |
| 18 | 29.2025 | 19.687 | air |  |
| 19 | 147.4207 | 5.1 | 1.94595 / 18 | element 10 |
| 20 | -72.6539 | 2 | air |  |
| 21 | -154.2306 | 1.51 | 1.56732 / 42.8 | element 11 |
| 22 | 45.8027 | 9.0554 | 1.55032 / 75.5 | element 12 |
| 23 | -55.2867 | 6.539 | air |  |
| 24 | -30.7259 | 2 | 1.68822 / 31.1 | element 13, asphere |
| 25 | -215.5886 | 13.42 | air | asphere |
| 26 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.004816 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 4.04714E-07 | 2.58016E-09 | 4.51006E-12 | -1.10997E-14 |
| 8 | 0 | 3.8726E-06 | 1.87609E-09 | 7.45815E-12 | -1.12514E-14 |
| 24 | 0 | 1.32764E-05 | 9.38299E-09 | -5.0085E-11 | 7.82519E-14 |
| 25 | 0 | 3.61044E-06 | 5.93299E-09 | -4.07704E-11 | 5.45033E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.0004 | mm | 0.196 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.00419 | mm | 0.0245 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.6892 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
