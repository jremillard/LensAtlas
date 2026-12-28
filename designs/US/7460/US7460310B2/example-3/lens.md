# Camera lens, 7 elements, 7.93 mm, f/2.89

- lens: US7460310B2/example-3
- source: US7460310B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.93
- f_number: 2.89
- half_field_deg: 15.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the lens". It has 7 elements and 3 aspheric surfaces. The focal length is 7.93 mm at
f/2.89, with a half field of 15.12 degrees.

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
- Half field: 15.125 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.006 | 1.55 | 1.84862 / 40 | element 1, asphere |
| 2 | 6.174 | 1.88 | air | asphere |
| 3 | 10.342 | 2.05 | 1.84666 / 23.9 | element 2 |
| 4 | 28.454 | 17.66 | air |  |
| 5 | infinity | -0.8 | air | stop |
| 6 | 5.425 | 2.55 | 1.80447 / 40.9 | element 3, asphere |
| 7 | infinity | 0.65 | 1.72825 / 28.5 | element 4 |
| 8 | 4.382 | 0.79 | air |  |
| 9 | 11.874 | 0.6 | 1.76182 / 26.5 | element 5 |
| 10 | 7.859 | 1.6 | 1.62299 / 58.2 | element 6 |
| 11 | -29.448 | 6.91 | air |  |
| 12 | 17.062 | 1.8 | 1.48749 / 70.2 | element 7 |
| 13 | 1266.784 | 5.2 | air |  |
| 14 | infinity | 1 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.49705 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.32833 | 8.15957E-07 | -1.39267E-07 | 5.8511E-09 | -3.87833E-11 | 0 |
| 2 | -1.04126 | 2.25136E-04 | 8.82013E-07 | 2.07016E-09 | 1.65137E-10 | 0 |
| 6 | -0.164642 | -1.31383E-04 | -1.40227E-06 | -1.30353E-07 | -1.63698E-09 | 7.71946E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.93 | mm | 0.0317 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
