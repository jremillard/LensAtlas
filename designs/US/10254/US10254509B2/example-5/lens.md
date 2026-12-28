# Camera lens, 13 elements, 24.49 mm, f/1.43

- lens: US10254509B2/example-5
- source: US10254509B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.49
- f_number: 1.43
- half_field_deg: 24.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image pickup lens". It has 13 elements and 7
aspheric surfaces. The focal length is 24.49 mm at f/1.43, with a half field of 24.05 degrees.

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
- Half field: 24.055 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.02 | 1 | 1.48749 / 70.23 | element 1 |
| 2 | 16.482 | 3.18 | air |  |
| 3 | 26.739 | 7 | 1.9027 / 31 | element 2, asphere |
| 4 | -35.394 | 1 | 1.64769 / 33.79 | element 3 |
| 5 | 14.054 | 11.4 | air |  |
| 6 | -13.956 | 1 | 1.85025 / 30.05 | element 4 |
| 7 | -22.238 | 0.2 | air |  |
| 8 | -45.704 | 5.87 | 1.58313 / 59.38 | element 5, asphere |
| 9 | -17.089 | 1 | air | asphere |
| 10 | infinity | 1 | air | stop |
| 11 | 30.788 | 9.04 | 1.59522 / 67.74 | element 6 |
| 12 | -22.492 | 1 | 1.85025 / 30.05 | element 7 |
| 13 | -32.851 | 0.2 | air |  |
| 14 | 330.238 | 1 | 1.53071 / 55.69 | element 8, asphere |
| 15 | 23.483 | 5.15 | air | asphere |
| 16 | 22.646 | 4.76 | 1.53071 / 55.69 | element 9, asphere |
| 17 | -535.37 | 1.45 | air | asphere |
| 18 | 114.859 | 3 | 1.7432 / 49.34 | element 10 |
| 19 | -166.459 | 0.2 | air |  |
| 20 | 31.695 | 1 | 1.68893 / 31.07 | element 11 |
| 21 | 14.971 | 3.51 | air |  |
| 22 | 78.208 | 2.32 | 1.804 / 46.57 | element 12 |
| 23 | -79.338 | 2.7 | air |  |
| 24 | -21.784 | 1 | 1.68893 / 31.07 | element 13 |
| 25 | -31.308 | 13.5 | air |  |
| 26 | infinity | 2 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.57574E-06 | -7.57764E-09 | 7.98133E-12 |
| 8 | 0 | 7.40922E-06 | 4.73722E-09 | 0 |
| 9 | 0 | 1.58406E-06 | 2.70273E-08 | 2.01202E-11 |
| 14 | 0 | -9.59358E-06 | -2.37979E-08 | 0 |
| 15 | 0 | 1.7279E-05 | -4.76454E-08 | 5.31156E-11 |
| 16 | 0 | -1.02055E-06 | -3.06189E-08 | 0 |
| 17 | 0 | -1.43982E-05 | 2.14247E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.49 | mm | 0.098 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.055 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
