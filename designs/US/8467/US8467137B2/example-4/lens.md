# Miniature camera lens, 5 elements, 3.812 mm, f/2.65

- lens: US8467137B2/example-4
- source: US8467137B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.812
- f_number: 2.65
- half_field_deg: 37.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens unit". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.812 mm at f/2.65, with a half field of 37.05
degrees.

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
- Half field: 37.053 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.713 | 0.605 | 1.535 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | -5.188 | 0.025 | air | 2 in the patent, asphere |
| 4 | 11.629 | 0.29 | 1.614 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 1.868 | 0.35 | air | 4 in the patent, asphere |
| 6 | 8.068 | 0.45 | 1.535 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 7.62 | 0.35 | air | 6 in the patent, asphere |
| 8 | -7.166 | 0.7 | 1.535 / 56.2 | 7 in the patent, element 4, asphere |
| 9 | -0.902 | 0.17 | air | 8 in the patent, asphere |
| 10 | -6.939 | 0.47 | 1.535 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | 1.049 | 0.43 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.553 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.112 | 3.636E-02 | -1.523E-02 | -4.869E-02 | 0 | 0 | 0 |
| 3 | 0 | 6.175E-02 | -1.849E-01 | 5.116E-02 | 0 | 0 | 0 |
| 4 | 0 | -7.981E-03 | 7.358E-02 | -2.527E-01 | 1.908E-01 | 0 | 0 |
| 5 | -0.5326 | -9.71E-02 | 3.39E-01 | -4.272E-01 | 2.613E-01 | -5.235E-02 | 0 |
| 6 | -0.8897 | -1.475E-01 | 5.695E-02 | 1.107E-01 | -8.72E-02 | 8.678E-03 | 0 |
| 7 | 0 | -1.327E-01 | 7.183E-03 | 2.671E-02 | -1.9E-03 | -2.762E-03 | 0 |
| 8 | 0 | -3.088E-02 | -1.489E-02 | -7.802E-02 | 7.15E-02 | -2.059E-02 | 0 |
| 9 | -4.031 | -1.308E-01 | 1.423E-01 | -1.448E-01 | 7.419E-02 | -1.303E-02 | 0 |
| 10 | 0 | -1.129E-01 | 3.835E-02 | -3.609E-03 | 0 | 0 | 0 |
| 11 | -7.506 | -1.076E-01 | 5.139E-02 | -1.854E-02 | 3.991E-03 | -4.714E-04 | 2.306E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.812 | mm | 0.0152 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
