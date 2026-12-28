# Camera lens, 14 elements, 41.2 mm, f/4.12

- lens: US8537249B2/embodiment-13
- source: US8537249B2
- example: Embodiment 13, TABLE-US-00049 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.2
- f_number: 4.12
- half_field_deg: 15.19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The focal length is 41.2
mm at f/4.12, with a half field of 15.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.1884 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.3991 | 4.5704 | 1.48749 / 70.4 | element 1 |
| 2 | -343.0262 | 0.15 | air |  |
| 3 | 45.9094 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 31.9579 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 90.3099 | 1.3146 | air |  |
| 6 | -323.9893 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 13.502 | 2.1606 | 1.94595 / 18 | element 5 |
| 8 | 29.033 | 1.3057 | air |  |
| 9 | -34.7538 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 154.0604 | 17.2763 | air |  |
| 11 | 17.4448 | 3.8192 | 1.73077 / 40.5 | element 7, asphere |
| 12 | 1224.2257 | 1.5039 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 30.587 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 11.475 | 3.1328 | 1.48749 / 70.4 | element 9 |
| 16 | 28.2596 | 1.6 | air |  |
| 17 | 19.2714 | 5 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -17.2633 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -28.1361 | 2.6 | air |  |
| 20 | 41.7576 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 16.8356 | 20.4361 | air |  |
| 22 | -21.3638 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 288.2 | 1.4965 | air |  |
| 24 | 49.6096 | 3.5826 | 1.84666 / 23.8 | element 14 |
| 25 | -58.1867 | 15.049894 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.48157E-05 | -1.02135E-07 | -5.32997E-10 | -3.87104E-11 |
| 12 | 0 | -7.26971E-06 | 5.27317E-08 | -4.12658E-09 | -1.24227E-11 |
| 17 | 0 | -3.67976E-05 | 1.80968E-07 | -4.33876E-09 | 3.84812E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.1998 | mm | 0.165 | printed | TABLE-US-00049 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.05 | mm | 0.0602 | printed | TABLE-US-00049 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.1884 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00049 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
