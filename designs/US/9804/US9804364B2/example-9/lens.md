# Miniature camera lens, 6 elements, 6.685 mm, f/2.4

- lens: US9804364B2/example-9
- source: US9804364B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.685
- f_number: 2.4
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 6.685 mm at f/2.4, with a half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.54 | 1.25 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -21.941 | 0.371 | air | asphere |
| 3 | infinity | -0.12 | air | stop |
| 4 | 5.856 | 0.978 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -5.854 | 0.372 | air | asphere |
| 6 | 15.43 | 0.53 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 3.5 | 0.471 | air | asphere |
| 8 | 5.573 | 0.61 | 1.5346 / 56.16 | element 4, asphere |
| 9 | 15.367 | 0.903 | air | asphere |
| 10 | -3.175 | 1.397 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -2.001 | 0.08 | air | asphere |
| 12 | 6.898 | 1.889 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.3 | 1.3 | air | asphere |
| 14 | infinity | 0.3 | 1.567 / 37.8 |  |
| 15 | infinity | 0.672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.974E-04 | 1.203E-05 | 6.17E-06 | 0 | 0 | 0 | 0 |
| 2 | 0 | 5.114E-03 | -1.456E-03 | 4.042E-04 | 0 | 0 | 0 | 0 |
| 4 | 0 | 1.29E-05 | -3.931E-03 | 7.606E-04 | -1.127E-04 | 0 | 0 | 0 |
| 5 | 0 | -1.257E-05 | -3.741E-03 | 6.957E-04 | -7.286E-05 | 0 | 0 | 0 |
| 6 | 0 | -4.89E-03 | 1.004E-03 | -2.249E-05 | 2.79E-05 | 0 | 0 | 0 |
| 7 | 0 | -1.782E-02 | 5.336E-03 | -1.158E-03 | 9.874E-05 | 0 | 0 | 0 |
| 8 | 0 | -1.191E-02 | -1.045E-04 | 1.854E-04 | -2.064E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.199E-03 | -1.103E-03 | 1.201E-04 | 9.121E-06 | 0 | 0 | 0 |
| 10 | 0 | 1.403E-02 | 1.664E-04 | 1.351E-04 | -1.018E-05 | 0 | 0 | 0 |
| 11 | -2.238 | -7.112E-03 | 7.637E-04 | 8.531E-05 | 1.001E-06 | -8.131E-07 | 0 | 0 |
| 12 | 0 | -1.358E-02 | 9.039E-04 | -1.517E-05 | -4.125E-06 | 2.944E-07 | -2.973E-09 | -1.458E-10 |
| 13 | -5.091 | -6.343E-03 | 4.707E-04 | -2.652E-05 | 8.36E-07 | -1.546E-08 | 1.423E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.685 | mm | 0.0267 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.5 deg | 5.98 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
