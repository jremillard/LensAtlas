# Camera lens, 6 elements, 14.28 mm, f/2.9

- lens: US8755132B2/example-3
- source: US8755132B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.28
- f_number: 2.9
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Wide angle optical system and image pickup
apparatus using the same". It has 6 elements and 2 aspheric surfaces. The focal length is 14.28 mm
at f/2.9, with a half field of 41.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.125 | 1.163 | 1.48749 / 70.23 | element 1 |
| 2 | 8.645 | 8.712 | air |  |
| 3 | 28.299 | 2.849 | 1.834 / 37.16 | element 2 |
| 4 | -12.755 | 0.646 | 1.60342 / 38.03 | element 3 |
| 5 | 3198.434 | 1.28 | air |  |
| 6 | infinity | 5.653 | air | stop |
| 7 | -11.281 | 0.814 | 1.75211 / 25.05 | element 4 |
| 8 | 28.071 | 4.847 | 1.72916 / 54.68 | element 5 |
| 9 | -12.025 | 0.15 | air |  |
| 10 | 53.589 | 2.201 | 1.85135 / 40.1 | element 6, asphere |
| 11 | -50.041 | 15.424 | air | asphere |
| 12 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -17.806 | -2.4032E-05 | -5.2713E-07 | 7.6589E-09 |
| 11 | -5.5958 | -9.0088E-06 | -5.2842E-07 | 7.8952E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.28 | mm | 0.0571 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
