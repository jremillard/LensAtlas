# Miniature camera lens, 3 elements, 4.2 mm, f/3.6

- lens: US7486328B2/example-3
- source: US7486328B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Picture-taking lens, image
pick-up unit and hand-held device". It has 3 elements and 6 aspheric surfaces. The focal length is
4.2 mm at f/3.6.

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
| 1 | 1.381 | 0.81 | 1.5318 / 56 | element 1, asphere |
| 2 | 3.554 | 0.12 | air | asphere |
| 3 | infinity | 0.81 | air | stop in the patent, stop |
| 4 | -1.17 | 0.78 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -1.001 | 0.1 | air | 4 in the patent, asphere |
| 6 | 20.774 | 0.83 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 2.514 | 0.2 | air | 6 in the patent, asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.1 | air | 8 in the patent |
| 10 | infinity | 0.41 | 1.51633 / 64.1 | 9 in the patent |
| 11 | infinity | 0.542301 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.67367 | 3.2732E-02 | 2.5328E-02 | 3.8474E-02 | -5.8957E-02 | 4.3374E-02 |
| 2 | -1.8211 | 6.6061E-03 | 1.6858E-01 | -2.4869E-01 | 2.089E-01 | 0 |
| 4 | -0.65333 | -6.1183E-02 | -2.8052E-01 | 5.1501E-01 | -4.7375E-01 | 0 |
| 5 | -2.0322 | -2.7314E-02 | 1.3116E-02 | -6.4362E-02 | 7.952E-02 | -2.3834E-02 |
| 6 | -3.1221 | -1.3397E-02 | 2.3937E-03 | -1.0023E-03 | 4.0079E-04 | -4.5838E-05 |
| 7 | -18.323 | -7.1356E-02 | 2.3212E-02 | -6.5192E-03 | 8.6438E-04 | -3.8382E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.54 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.6 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
