# Wide-angle lens, 6 elements, 3.205 mm, f/2.03

- lens: US11314044B2/embodiment-2
- source: US11314044B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.205
- f_number: 2.03
- half_field_deg: 45.23
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.205 mm at f/2.03, with a half field of
45.23 degrees.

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
- Half field: 45.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop in the patent, stop |
| 2 | 5.461 | 0.273 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 9.609 | 0.029 | air | 2 in the patent, asphere |
| 4 | 2.159 | 0.528 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -13.142 | 0.163 | air | 4 in the patent, asphere |
| 6 | 25.048 | 0.21 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 4.175 | 0.334 | air | 6 in the patent, asphere |
| 8 | -3.323 | 0.403 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.932 | 0.112 | air | 8 in the patent, asphere |
| 10 | -0.795 | 0.301 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.155 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.044 | 0.896 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.071 | 1.01 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -19.928 | -1.4469E-01 | -6.5978E-02 | 8.258E-02 | 1.2795E-01 | -8.7378E-01 | 1.4966E+00 | -8.3992E-01 |
| 3 | -135.85 | -2.9856E-01 | 2.2272E-01 | -1.5525E-01 | -4.561E-02 | 3.3503E-01 | -4.3228E-01 | 2.1092E-01 |
| 4 | -8.2808 | -1.3253E-03 | 1.4418E-01 | -1.2136E-01 | -8.4051E-02 | 3.8686E-02 | 8.7306E-02 | -8.211E-02 |
| 5 | -50.486 | -1.1765E-02 | -8.6598E-02 | -1.9677E-01 | 1.8084E-01 | 3.2683E-02 | 7.8589E-03 | -5.8851E-02 |
| 6 | 143.67 | -1.3514E-01 | -1.3743E-01 | -6.7162E-02 | 2.3108E-01 | 1.724E-01 | -7.4577E-02 | -9.816E-02 |
| 7 | 3.3828 | -5.2292E-02 | -7.2837E-02 | 2.412E-02 | 8.5914E-02 | 2.1713E-02 | -4.116E-02 | 1.7283E-02 |
| 8 | -0.69174 | -1.2303E-01 | 3.6951E-02 | 1.5255E-02 | -4.7023E-02 | -2.8868E-02 | 7.9846E-02 | 1.591E-03 |
| 9 | 1.527 | -1.0901E-01 | 5.609E-02 | 2.6385E-02 | 1.0652E-02 | 1.32E-02 | 5.6361E-03 | -3.187E-03 |
| 10 | -5.9957 | -5.5761E-03 | 5.5509E-03 | 9.072E-03 | -1.6546E-03 | -5.1269E-03 | -1.6705E-03 | 1.0619E-03 |
| 11 | -3.7752 | 4.2478E-02 | -1.704E-02 | -1.4345E-03 | 3.366E-04 | 1.7373E-04 | 3.4751E-05 | -5.0747E-05 |
| 12 | -7.0924 | -7.2607E-02 | 1.1081E-02 | 1.3028E-04 | -4.471E-05 | -5.3835E-06 | -2.0554E-06 | 3.2409E-07 |
| 13 | -4.3575 | -3.8288E-02 | 6.8664E-03 | -9.4569E-04 | 5.2929E-05 | -4.6754E-07 | -7.0713E-08 | 8.3637E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.205 | mm | 0.0128 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.23 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
