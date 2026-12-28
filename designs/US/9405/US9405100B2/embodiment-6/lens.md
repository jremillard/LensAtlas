# Miniature camera lens, 6 elements, 3.62 mm, f/2.35

- lens: US9405100B2/embodiment-6
- source: US9405100B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.35
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.62 mm at f/2.35, with a
half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.148 | air | stop |
| 2 | 1.962 | 0.418 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.881 | 0.05 | air | asphere |
| 4 | 2.961 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.692 | 0.185 | air | asphere |
| 6 | 3.007 | 0.362 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.745 | 0.321 | air | asphere |
| 8 | -12.116 | 0.435 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.9 | 0.3 | air | asphere |
| 10 | -0.916 | 0.25 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.367 | 0.128 | air | asphere |
| 12 | 1.31 | 0.787 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.075 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.426 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.46664 | -2.1799E-04 | 1.3945E-02 | 5.2083E-04 | -7.4073E-02 | 1.711E-01 | -1.4692E-01 | 0 |
| 3 | -40 | -5.3426E-02 | 1.7055E-01 | -2.5636E-01 | -3.8467E-02 | 7.3654E-02 | -6.9236E-02 | 0 |
| 4 | -30.098 | -6.9007E-02 | 6.3894E-02 | -6.9036E-02 | -3.1084E-01 | 7.7073E-02 | 2.8732E-02 | 0 |
| 5 | -7.5608 | -3.8393E-02 | 9.334E-03 | 7.0595E-02 | -3.5385E-01 | 2.6333E-01 | -4.5979E-02 | 0 |
| 6 | -4.8799 | -9.5062E-02 | -3.7983E-02 | 7.2969E-02 | -1.9872E-02 | 1.8507E-02 | 0 | 0 |
| 7 | 1.9273 | -9.2795E-02 | -3.5163E-02 | -6.9952E-02 | 5.1614E-02 | 3.6115E-02 | 0 | 0 |
| 8 | -1 | -8.7034E-02 | -2.2875E-02 | 2.4491E-02 | -7.1043E-02 | -2.0087E-02 | 1.8513E-01 | -1.0137E-01 |
| 9 | 1.0135 | -4.583E-02 | -4.7613E-03 | 3.7893E-02 | 5.4155E-02 | -6.8905E-03 | -1.018E-02 | 0 |
| 10 | -6.1714 | -1.0529E-01 | -2.1382E-02 | 1.6663E-01 | -7.8022E-02 | -1.2281E-02 | 1.147E-02 | -1.7129E-03 |
| 11 | -0.63844 | 1.3602E-01 | -6.0425E-02 | 2.3794E-02 | 1.48E-02 | -4.3372E-03 | -4.6163E-03 | 1.447E-03 |
| 12 | -12.851 | -1.7692E-01 | 9.2596E-02 | -5.8046E-02 | 3.2694E-02 | -1.0164E-02 | 1.5482E-03 | -9.1665E-05 |
| 13 | -5.3345 | -8.0147E-02 | 3.3015E-02 | -1.2613E-02 | 3.5304E-03 | -6.5395E-04 | 6.9323E-05 | -3.0797E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.05 | mm | 0.112 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.08 | mm | 0.0326 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.53 | mm | 0.0442 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 70.78 | mm | 0.566 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
