# Miniature camera lens, 5 elements, 4.86 mm

- lens: US8913155B2/example-1
- source: US8913155B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image forming optical system, image
pickup apparatus using the same, and information processing apparatus". It has 5 elements and 10
aspheric surfaces. The focal length is 4.86 mm.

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
- Field: image heights up to 4.005.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 2.401 | 0.52 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -10.74 | 0.13 | air | asphere |
| 4 | 7.578 | 0.32 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 1.958 | 0.27 | air | asphere |
| 6 | 4.224 | 0.44 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 34.692 | 0.8 | air | asphere |
| 8 | -2 | 0.63 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -1.086 | 0.29 | air | asphere |
| 10 | 7.512 | 0.68 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.396 | 0.75 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.324 | 1.66076E-03 | -3.90365E-03 | -9.33614E-04 | -1.34428E-04 | 0 | 0 |
| 3 | -65.44 | 6.88876E-03 | 3.1592E-02 | -4.49798E-02 | 2.0371E-02 | 0 | 0 |
| 4 | -47.348 | -3.33173E-02 | 1.40676E-01 | -1.35475E-01 | 4.83422E-02 | 0 | 0 |
| 5 | -8.07 | 1.08057E-02 | 8.76319E-02 | -8.03573E-02 | 2.35495E-02 | 0 | 0 |
| 6 | -44.127 | 9.06254E-03 | -3.08109E-02 | 3.92899E-02 | -1.18424E-02 | 0 | 0 |
| 7 | 0.784 | -2.2901E-02 | 6.12065E-03 | -1.35306E-02 | 7.78729E-03 | 0 | 0 |
| 8 | -0.303 | -4.19019E-03 | -6.58463E-04 | 7.05634E-03 | -3.77606E-03 | -1.55491E-05 | 0 |
| 9 | -1.559 | 1.69598E-02 | -2.21033E-02 | 8.26692E-03 | 1.83657E-03 | -7.35257E-04 | 0 |
| 10 | -438.512 | -2.17832E-02 | 1.20323E-03 | 5.91454E-04 | -8.67482E-05 | 3.54084E-06 | -1.20847E-08 |
| 11 | -7.775 | -3.07518E-02 | 5.44554E-03 | -8.17781E-04 | 6.80091E-05 | -2.19957E-06 | 1.27436E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the patent prints this height with the tables.
- Aperture: the plots of the patent are labelled with this F-number.
