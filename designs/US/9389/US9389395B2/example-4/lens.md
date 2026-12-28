# Miniature camera lens, 4 elements, 2.68 mm, f/2.3

- lens: US9389395B2/example-4
- source: US9389395B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.3
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.68 mm at f/2.3, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop in the patent, stop |
| 2 | 1.856 | 0.702 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -2.564 | 0.016 | air | 2 in the patent, asphere |
| 4 | 5.695 | 0.19 | 1.6349 / 23.97 | 3 in the patent, element 2, asphere |
| 5 | 1.557 | 0.473 | air | 4 in the patent, asphere |
| 6 | -2.612 | 0.684 | 1.5348 / 55.66 | 5 in the patent, element 3, asphere |
| 7 | -0.644 | 0.043 | air | 6 in the patent, asphere |
| 8 | 2.082 | 0.353 | 1.5348 / 55.66 | 7 in the patent, element 4, asphere |
| 9 | 0.543 | 0.33 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.652 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.376E-02 | -3.38E-02 | -1.207E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | -1.579E-01 | 4.799E-01 | -5.332E-01 | -8.536E-03 | 0 | 0 | 0 |
| 4 | 0 | -3.448E-01 | 8.347E-01 | -5.726E-01 | 2.112E-02 | 0 | 0 | 0 |
| 5 | 0 | -2.117E-01 | 2.76E-01 | 2.162E-02 | -1.253E-01 | 0 | 0 | 0 |
| 6 | 0 | 1.673E-01 | -3.012E-01 | 3.276E-01 | -1.236E-01 | 0 | 0 | 0 |
| 7 | -4.308 | -1.851E-01 | 2.02E-01 | -3.056E-01 | 3.281E-01 | -1.092E-01 | 0 | 0 |
| 8 | 0 | -3.048E-01 | 4.931E-02 | 2.808E-02 | 6.462E-03 | -1.768E-02 | 6.816E-03 | -8.452E-04 |
| 9 | -4.558 | -1.368E-01 | 4.998E-02 | -9.423E-03 | -2.415E-03 | 1.933E-03 | -4.712E-04 | 4.178E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 2.29 | mm | 0.0458 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
