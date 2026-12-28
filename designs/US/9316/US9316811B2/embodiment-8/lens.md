# Miniature camera lens, 6 elements, 2.86 mm, f/2.05

- lens: US9316811B2/embodiment-8
- source: US9316811B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.05
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.86 mm at f/2.05, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.152 | air | stop |
| 2 | 1.575 | 0.385 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.872 | 0.085 | air | asphere |
| 4 | -3.486 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | -22.103 | 0.419 | air | asphere |
| 6 | -49.567 | 0.284 | 1.634 / 23.8 | element 3, asphere |
| 7 | 12.706 | 0.214 | air | asphere |
| 8 | -3.343 | 0.75 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.702 | 0.231 | air | asphere |
| 10 | -82.275 | 0.23 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.851 | 0.108 | air | asphere |
| 12 | 2.591 | 0.331 | 1.614 / 25.6 | element 6, asphere |
| 13 | 2.469 | 0.36 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.7206 | 1.6239E-01 | -2.5585E-02 | -3.2867E-01 | 8.1576E-01 | -1.0378E+00 | 6.4538E-01 | -1.8782E-01 |
| 3 | -27.249 | 3.894E-02 | 1.0705E-01 | -8.374E-01 | 2.2233E+00 | -3.0022E+00 | 1.8875E+00 | -4.7943E-01 |
| 4 | -75.698 | -5.7007E-02 | 5.8275E-01 | -2.0802E+00 | 4.2624E+00 | -4.9158E+00 | 2.8855E+00 | -6.3561E-01 |
| 5 | -1 | 1.3079E-01 | -4.0948E-01 | 1.1604E+00 | -2.3904E+00 | 2.8601E+00 | -1.8838E+00 | 5.0695E-01 |
| 6 | -1 | -1.7237E-01 | -8.2379E-01 | 3.2188E+00 | -7.5506E+00 | 1.0185E+01 | -7.0956E+00 | 1.9743E+00 |
| 7 | 89.948 | -6.4051E-02 | -5.0532E-01 | 1.2578E+00 | -1.8871E+00 | 1.9611E+00 | -1.1645E+00 | 2.9378E-01 |
| 8 | 4.6978 | 5.7434E-02 | 1.0856E-01 | -9.3685E-01 | 1.7347E+00 | -1.3661E+00 | 4.9719E-01 | -6.7591E-02 |
| 9 | -3.8217 | -2.7109E-01 | 3.6881E-01 | -3.6595E-01 | -2.2306E-02 | 3.0745E-01 | -1.8093E-01 | 3.1331E-02 |
| 10 | -1 | -2.8372E-01 | 5.2253E-01 | -6.2559E-01 | 4.2495E-01 | -1.5966E-01 | 3.1159E-02 | -2.4739E-03 |
| 11 | -6.736 | -9.5289E-01 | 1.6405E+00 | -1.4066E+00 | 6.437E-01 | -1.6139E-01 | 2.0908E-02 | -1.0933E-03 |
| 12 | -0.30024 | -5.0917E-01 | 7.5366E-01 | -6.1328E-01 | 2.5553E-01 | -5.5674E-02 | 5.9893E-03 | -2.49E-04 |
| 13 | -0.56415 | 1.09E-01 | -2.3635E-01 | 1.5146E-01 | -5.191E-02 | 9.8357E-03 | -9.5868E-04 | 3.6925E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.56 | mm | 0.0525 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.92 | mm | 0.127 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.55 | mm | 0.0124 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2673.99 | mm | 21.4 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
