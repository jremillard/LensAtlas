# Miniature camera lens, 5 elements, 3.06 mm, f/2.4

- lens: US10088653B2/example-9
- source: US10088653B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 2.4
- half_field_deg: 44.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.06 mm at f/2.4, with a half field
of 44.6 degrees.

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
- Half field: 44.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1802 | air | stop in the patent, stop |
| 2 | 1.0528 | 0.4445 | 1.53 / 55.9 | 1 in the patent, element 1, asphere |
| 3 | 2.3783 | 0.1986 | air | 2 in the patent, asphere |
| 4 | -395.9684 | 0.2199 | 1.54 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -21.0883 | 0.2628 | air | 4 in the patent, asphere |
| 6 | -141.3412 | 0.2414 | 1.64 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 5.4324 | 0.2944 | air | 6 in the patent, asphere |
| 8 | 3.5794 | 0.6542 | 1.54 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -1.2754 | 0.26 | air | 8 in the patent, asphere |
| 10 | -0.791 | 0.2422 | 1.54 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2129.6477 | 0.189 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3333 | air | 12 in the patent |
| 14 | infinity | -0.010094 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2594 | 1.0004E-01 | 9.5026E-01 | -7.7991E+00 | 3.887E+01 | -1.0987E+02 | 1.6434E+02 | -1.0102E+02 |
| 3 | -23.0258 | 1.9437E-01 | -3.0378E-01 | -8.1276E-01 | 7.0244E+00 | -2.7642E+01 | 3.9638E+01 | -1.3109E+01 |
| 4 | 97.4473 | -2.7912E-01 | 1.2868E+00 | -1.439E+01 | 7.5322E+01 | -2.2306E+02 | 3.3893E+02 | -1.8368E+02 |
| 5 | 164.8979 | -2.0303E-01 | -6.7207E-01 | 8.7067E+00 | -5.2996E+01 | 1.7468E+02 | -2.9375E+02 | 2.1071E+02 |
| 6 | -86.3703 | -6.4695E-01 | 5.7521E-01 | 5.9838E-01 | -1.1169E+01 | 3.6162E+01 | -5.3075E+01 | 3.0083E+01 |
| 7 | 4.2096 | -6.4195E-01 | 1.0002E+00 | -1.913E+00 | 2.4726E+00 | -1.5747E+00 | 4.3981E-01 | -4.4262E-02 |
| 8 | -5.864 | -2.2797E-01 | 2.1419E-01 | -2.7544E-01 | 1.4713E-01 | -1.8368E-02 | -6.1964E-03 | 1.3254E-03 |
| 9 | -10.6692 | -3.9375E-01 | 7.2906E-01 | -6.512E-01 | 3.2069E-01 | -8.8561E-02 | 1.2699E-02 | -7.3236E-04 |
| 10 | -1.1544 | 2.2101E-01 | -5.2639E-02 | 6.1305E-03 | -3.4212E-04 | 8.5771E-06 | -7.5264E-09 | 8.5296E-09 |
| 11 | -83.8496 | 1.3042E-02 | -2.7313E-02 | 6.3772E-03 | -6.2344E-04 | 2.7873E-05 | -5.2283E-07 | 2.697E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0122 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, focal
  length, number of surfaces.
- **Doubtful value** `f` (calculated 3.08097): the table gives the indices with two decimals only,
  so the calculated focal length is 3.081 (printed 3.06).
