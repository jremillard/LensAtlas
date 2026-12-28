# Miniature camera lens, 6 elements, 3.247 mm, f/2.05

- lens: US11209625B2/embodiment-2
- source: US11209625B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.247
- f_number: 2.05
- half_field_deg: 44.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.247 mm at f/2.05, with a half field
of 44.83 degrees.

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
- Half field: 44.825 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 2.146 | 0.381 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 26.202 | 0.134 | air | 2 in the patent, asphere |
| 4 | -25.834 | 0.287 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -29.608 | 0.064 | air | 4 in the patent, asphere |
| 6 | 10.419 | 0.22 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 6.359 | 0.293 | air | 6 in the patent, asphere |
| 8 | -4.006 | 0.396 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.938 | 0.264 | air | 8 in the patent, asphere |
| 10 | -0.784 | 0.241 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.094 | 0.06 | air | 10 in the patent, asphere |
| 12 | 1.01 | 0.804 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.992 | 1.071 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.4014 | -6.0118E-02 | -8.2004E-02 | 3.1487E-01 | -5.441E-01 | -5.2244E-01 | 2.2201E+00 | -1.6458E+00 |
| 3 | 63.011 | -5.0591E-02 | 5.9758E-02 | -4.8023E-02 | -1.0614E-01 | -2.2379E-01 | 1.3376E+00 | -1.5473E+00 |
| 4 | 1025.6 | 1.5343E-02 | 3.0352E-02 | 5.7202E-02 | -3.0238E-01 | -6.4908E-01 | 2.5168E+00 | -2.7189E+00 |
| 5 | -93.543 | -6.2826E-02 | -6.9158E-02 | -6.4567E-02 | 1.0352E-02 | -1.9254E-01 | 3.0218E-01 | -2.8505E-01 |
| 6 | 115.21 | -1.52E-01 | -1.2965E-01 | -7.4801E-02 | 1.7854E-01 | 1.7115E-01 | -4.9751E-02 | -9.3149E-02 |
| 7 | 1.7788 | -5.4813E-02 | -9.3005E-02 | -3.9759E-03 | 7.7768E-02 | 3.5394E-02 | -4.6E-02 | 2.6278E-02 |
| 8 | -4.4913 | -1.1625E-01 | 2.9037E-02 | 6.917E-03 | -4.6258E-02 | -2.8124E-02 | 7.7416E-02 | -1.1566E-02 |
| 9 | 1.5066 | -1.0771E-01 | 5.527E-02 | 2.3224E-02 | 7.6645E-03 | 1.2913E-02 | 7.0776E-03 | -2.3475E-03 |
| 10 | -5.804 | -1.1168E-02 | 1.5783E-03 | 9.7164E-03 | -8.5334E-04 | -4.9124E-03 | -1.9964E-03 | 1.1713E-03 |
| 11 | -4.0124 | 5.1526E-02 | -1.3914E-02 | -1.2566E-03 | 3.0259E-04 | 2.2569E-04 | 2.8569E-05 | -2.2168E-05 |
| 12 | -7.2114 | -6.9139E-02 | 1.0837E-02 | 8.3491E-05 | -4.9531E-05 | -5.1273E-06 | -2.0676E-06 | 3.3958E-07 |
| 13 | -4.4817 | -3.9168E-02 | 7.2404E-03 | -9.4019E-04 | 5.2863E-05 | -5.1177E-07 | -5.4626E-08 | 1.2878E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.247 | mm | 0.013 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.825 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
