# Miniature camera lens, 3 elements, 3.86 mm, f/4.12

- lens: US7218461B2/example-8
- source: US7218461B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 4.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.86 mm at f/4.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.171 | 0.93 | 1.51633 / 64.1 | element 1, asphere |
| 2 | 2.479 | 0.18 | air | asphere |
| 3 | infinity | 0.5 | air | stop in the patent, stop |
| 4 | -0.722 | 0.55 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -0.722 | 0.35 | air | 4 in the patent, asphere |
| 6 | -5.839 | 0.89 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 15.726 | 0.5 | air | 6 in the patent, asphere |
| 8 | infinity | 0.09 | 1.7415 / 14.7 | 7 in the patent |
| 9 | infinity | 0.634936 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.11297 | 1.8353E-02 | -3.5559E-04 | 9.0423E-03 | 1.0582E-01 | -1.9049E-01 | 1.1853E-01 |
| 2 | 5.2909 | -2.8948E-02 | 1.5098E-01 | -1.0492E+00 | 3.36E+00 | -3.1224E+00 | 0 |
| 4 | 0.39847 | -1.6068E-01 | 7.4006E-01 | -7.5813E-01 | -2.9168E+00 | 2.3551E+00 | 0 |
| 5 | -1.6053 | -3.0156E-01 | 3.207E-03 | 1.0585E-04 | -3.4257E-02 | -3.653E-01 | 0 |
| 6 | 5.8134 | 6.5464E-02 | -2.2505E-02 | 5.3411E-04 | 3.1387E-04 | 1.6295E-04 | -3.6864E-05 |
| 7 | 50 | -7.1324E-02 | 2.4613E-02 | -6.7158E-03 | 4.4484E-04 | 8.2289E-05 | -1.3785E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Image height 2.2 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
