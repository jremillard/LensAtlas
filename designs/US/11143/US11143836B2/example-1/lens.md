# Wide-angle lens, 11 elements, 7.54 mm, f/3.58

- lens: US11143836B2/example-1
- source: US11143836B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.54
- f_number: 3.58
- half_field_deg: 48.17
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SZ DJI TECHNOLOGY CO., LTD. from the patent "Zoom lens, imaging device, movable
object, and system". It has 11 elements and 6 aspheric surfaces. The focal length is 7.54 mm at
f/3.58, with a half field of 48.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.167 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.4169 | 1.25 | 1.497 / 81.61 | element 1 |
| 2 | 22.56 | 0.95 | air |  |
| 3 | 22.7094 | 1.269 | 1.497 / 81.61 | element 2 |
| 4 | 8.1063 | 5.445 | air |  |
| 5 | 74.1814 | 1.269 | 1.497 / 81.61 | element 3, asphere |
| 6 | 8.7017 | 4.19 | air | asphere |
| 7 | 14.2495 | 1.363 | 1.95375 / 32.32 | element 4 |
| 8 | 20.5557 | 11.339 | air |  |
| 9 | 11.2431 | 3.047 | 1.59201 / 67.02 | element 5, asphere |
| 10 | -57.3557 | 0 | air | asphere |
| 11 | infinity | 2.976 | air | stop in the patent, stop |
| 12 | -75.0514 | 0.8 | 1.755201 / 27.5795 | 11 in the patent, element 6 |
| 13 | 7.3021 | 3.415 | 1.497 / 81.61 | 12 in the patent, element 7 |
| 14 | -14.6233 | 0.431 | air | 13 in the patent |
| 15 | 14.5424 | 2.062 | 1.92286 / 20.88 | 14 in the patent, element 8 |
| 16 | -13.5782 | 0.1 | air | 15 in the patent |
| 17 | -19.1441 | 1.256 | 1.497 / 81.61 | 16 in the patent, element 9 |
| 18 | -9.2012 | 0.9 | 1.84666 / 23.78 | 17 in the patent, element 10 |
| 19 | 10.424 | 2.28 | air | 18 in the patent |
| 20 | 21.9579 | 1.869 | 1.59201 / 67.02 | 19 in the patent, element 11, asphere |
| 21 | -80 | 8.788 | air | 20 in the patent, asphere |
| 22 | infinity | 0.020401 | air | 21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.59777E-05 | 3.95992E-07 | -5.93608E-09 | 6.2608E-12 |
| 6 | 0 | -1.80789E-04 | -2.49179E-06 | 8.78091E-09 | -8.01188E-10 |
| 9 | 0 | 1.14409E-05 | 1.0827E-06 | 1.5449E-07 | 0 |
| 10 | 0 | 2.24748E-04 | 2.44633E-06 | 2.5133E-07 | 0 |
| 20 | 0 | 1.60635E-04 | 1.12852E-06 | 4.45422E-08 | 0 |
| 21 | 0 | 2.24457E-04 | 2.14617E-07 | 7.22202E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.54 | mm | 0.0302 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
