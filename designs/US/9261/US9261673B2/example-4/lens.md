# Camera lens, 7 elements, 11.52 mm, f/2.8

- lens: US9261673B2/example-4
- source: US9261673B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.52
- f_number: 2.8
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and 14
aspheric surfaces. The focal length is 11.52 mm at f/2.8, with a half field of 27.9 degrees.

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
- Half field: 27.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.117 | 1.025 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -53.792 | -0.065 | air | asphere |
| 3 | infinity | 0.121 | air | stop |
| 4 | 33.647 | 0.385 | 1.6355 / 24 | element 2, asphere |
| 5 | 6.316 | 0.111 | air | asphere |
| 6 | 11.172 | 0.746 | 1.5346 / 56.1 | element 3, asphere |
| 7 | 261.521 | 0.961 | air | asphere |
| 8 | -4.905 | 1.202 | 1.5346 / 56.1 | element 4, asphere |
| 9 | -4.564 | 0.1 | air | asphere |
| 10 | -63.334 | 1.035 | 1.6355 / 24 | element 5, asphere |
| 11 | -18.755 | 2.149 | air | asphere |
| 12 | 8.382 | 1.036 | 1.6355 / 24 | element 6, asphere |
| 13 | 5.211 | 1.755 | air | asphere |
| 14 | 7.275 | 0.599 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 4.224 | 0.7 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.259 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.207E-03 | -6.989E-05 | -7.646E-05 | 6.537E-06 | -4.816E-07 | -8.199E-08 | 3.638E-09 |
| 2 | 0 | 1.851E-02 | -1.657E-02 | 5.668E-03 | -9.618E-04 | 3.914E-05 | 9.359E-06 | -9.285E-07 |
| 4 | 0 | 2.025E-02 | -2.097E-02 | 7.489E-03 | -1.365E-03 | 7.992E-05 | 1.014E-05 | -1.285E-06 |
| 5 | 0 | 1.323E-02 | -1.195E-02 | 2.773E-03 | -3.309E-04 | 9.229E-06 | 1.525E-06 | 2.021E-08 |
| 6 | 0 | 1.386E-02 | -7.321E-03 | 1.465E-03 | -1.613E-04 | 1.051E-05 | 4.523E-07 | -7.458E-08 |
| 7 | 0 | -4.107E-03 | -6.095E-04 | 2.313E-04 | -1.564E-05 | -1.063E-06 | -4.057E-07 | 1.971E-08 |
| 8 | 0 | -7.452E-03 | 2.441E-04 | 1.544E-04 | -4.022E-05 | -1.261E-07 | 2.097E-07 | 2.056E-08 |
| 9 | 0 | -1.153E-03 | 4.274E-04 | -1.137E-05 | 5.141E-07 | -1.679E-06 | 6.825E-08 | 2.075E-08 |
| 10 | 0 | -2.008E-03 | -5.326E-04 | -6.927E-05 | 3.698E-06 | -9.083E-07 | -2.415E-08 | 2.387E-09 |
| 11 | 0 | -2.664E-03 | -4.928E-04 | 6.485E-06 | -1.39E-06 | 2.179E-08 | 2.943E-09 | 2.577E-11 |
| 12 | 0 | -7.128E-03 | -1.704E-06 | -2.063E-06 | 3.368E-07 | 1.676E-08 | 5.661E-10 | -9.29E-11 |
| 13 | 0 | -7.959E-03 | 1.161E-04 | 1.846E-06 | -1.411E-07 | 2.493E-09 | -4.883E-11 | -1.244E-12 |
| 14 | 0 | -1.477E-02 | 4.361E-04 | 2.104E-07 | 9.535E-08 | -2.529E-09 | -4.606E-10 | 1.104E-11 |
| 15 | -5.017 | -8.878E-03 | 3.107E-04 | -7.809E-06 | 1.765E-07 | 8.693E-09 | -5.836E-10 | 8.814E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.52 | mm | 0.0461 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The second A4 of surface 11 (2.943E-09) is read as A14.
