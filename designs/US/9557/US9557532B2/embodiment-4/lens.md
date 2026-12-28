# Miniature camera lens, 6 elements, 4.13 mm, f/2.3

- lens: US9557532B2/embodiment-4
- source: US9557532B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 2.3
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.13 mm at f/2.3, with a half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.344 | air | stop |
| 2 | 1.408 | 0.419 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.214 | 0.085 | air | asphere |
| 4 | 2.37 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.381 | 0.148 | air | asphere |
| 6 | 3.121 | 0.623 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.269 | 0.193 | air | asphere |
| 8 | -47.178 | 0.24 | 1.544 / 55.9 | element 4, asphere |
| 9 | 35.793 | 0.534 | air | asphere |
| 10 | -1.095 | 0.298 | 1.634 / 23.8 | element 5, asphere |
| 11 | -1.324 | 0.127 | air | asphere |
| 12 | 3.748 | 0.891 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.974 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.31467 | -1.1051E-02 | 4.459E-02 | -7.3014E-02 | 2.5003E-02 | 9.3436E-02 | -5.832E-02 | 0 |
| 3 | -15.461 | -3.9185E-02 | 1.9751E-01 | -6.9523E-02 | -1.8819E-02 | 4.0514E-02 | -4.9178E-03 | 0 |
| 4 | -30.331 | -9.6879E-02 | 1.3319E-01 | 6.9338E-02 | -1.9691E-01 | 6.7194E-02 | 5.6841E-03 | 0 |
| 5 | -6.698 | 2.4404E-02 | 8.4389E-02 | 1.0978E-01 | -2.6933E-01 | 1.1826E-01 | 5.7428E-02 | 0 |
| 6 | -21.687 | 6.94E-02 | 1.2295E-02 | -1.8062E-02 | 1.7628E-02 | 2.0432E-03 | 0 | 0 |
| 7 | -88.719 | -1.3587E-01 | 1.485E-02 | -2.3E-02 | -2.4537E-02 | 2.4427E-02 | 0 | 0 |
| 8 | -61.88 | -1.5083E-01 | -1.3804E-01 | -5.8529E-02 | 8.126E-03 | 2.1865E-02 | 6.8645E-02 | -6.0717E-02 |
| 9 | -42.992 | -3.2635E-02 | -8.2715E-02 | 1.5211E-02 | 1.7621E-02 | -4.8225E-03 | 1.675E-03 | 0 |
| 10 | -4.5156 | -9.6215E-02 | -7.3156E-03 | 9.0877E-02 | -6.052E-02 | -3.4512E-03 | 4.1214E-03 | -5.6515E-04 |
| 11 | -0.55643 | 4.8271E-02 | -3.7091E-02 | 3.2445E-02 | 9.8039E-03 | -5.1224E-03 | -3.9495E-03 | 1.476E-03 |
| 12 | -70.568 | -1.796E-01 | 9.6265E-02 | -6.5224E-02 | 3.8467E-02 | -1.2281E-02 | 1.8986E-03 | -1.1246E-04 |
| 13 | -10.718 | -6.0086E-02 | 2.6385E-02 | -1.3446E-02 | 4.4744E-03 | -9.1118E-04 | 1.0148E-04 | -4.7057E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.26 | mm | 0.0341 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.76 | mm | 0.0461 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -37.36 | mm | 0.299 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.04 | mm | 0.16 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.53 | mm | 0.0762 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
