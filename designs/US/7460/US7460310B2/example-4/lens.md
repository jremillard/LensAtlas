# Camera lens, 7 elements, 7.85 mm, f/2.81

- lens: US7460310B2/example-4
- source: US7460310B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.85
- f_number: 2.81
- half_field_deg: 15.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the lens". It has 7 elements and 3 aspheric surfaces. The focal length is 7.85 mm at
f/2.81, with a half field of 15.25 degrees.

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
- Half field: 15.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.707 | 1.4 | 1.883 / 40.8 | element 1, asphere |
| 2 | 6.579 | 1.89 | air | asphere |
| 3 | 10.136 | 1.7 | 1.84666 / 23.9 | element 2 |
| 4 | 20.952 | 17.64 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 5.165 | 2.47 | 1.8061 / 40.9 | element 3, asphere |
| 7 | -41.754 | 0.21 | air |  |
| 8 | -32.627 | 0.61 | 1.72825 / 28.5 | element 4 |
| 9 | 4.18 | 0.6 | air |  |
| 10 | 11.169 | 0.4 | 1.90136 / 31.6 | element 5 |
| 11 | 7.312 | 1.62 | 1.63854 / 55.4 | element 6 |
| 12 | -22.186 | 6.94 | air |  |
| 13 | 27.721 | 1.45 | 1.48749 / 70.2 | element 7 |
| 14 | 269.441 | 3.97 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.509877 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.68232 | -1.85834E-06 | -8.50891E-08 | -4.09423E-09 | -5.70978E-12 |
| 2 | -1.04294 | 2.15754E-04 | 3.22993E-06 | -7.72372E-08 | 4.18884E-10 |
| 6 | -0.397654 | 4.83993E-06 | 2.44915E-06 | -4.14938E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.85 | mm | 0.0314 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
