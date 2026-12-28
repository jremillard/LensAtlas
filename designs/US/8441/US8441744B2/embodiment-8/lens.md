# Miniature camera lens, 4 elements, 4.52 mm, f/2.85

- lens: US8441744B2/embodiment-8
- source: US8441744B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 2.85
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
4 elements and 8 aspheric surfaces. The focal length is 4.52 mm at f/2.85, with a half field of 31.8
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
- Half field: 31.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.156 | air | stop |
| 2 | 1.51376 | 0.581 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.27171 | 0.05 | air | asphere |
| 4 | 2.42764 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 5 | 25.5508 | 0.592 | air | asphere |
| 6 | -1.00652 | 0.497 | 1.632 / 23.4 | element 3, asphere |
| 7 | -1.2481 | 0.415 | air | asphere |
| 8 | -90.9091 | 1.221 | 1.544 / 55.9 | element 4, asphere |
| 9 | 4.234 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.224 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.26054 | -1.75645E-02 | -1.76291E-02 | 8.42397E-02 | -3.36304E-01 | 1.9336E-01 | 1.39986E-01 | -3.32217E-01 |
| 3 | -1 | -5.41182E-01 | -5.05444E-02 | 5.89008E-01 | -3.64661E-01 | -1.9881E-01 | -9.4878E-02 | 1.9685E-01 |
| 4 | -1 | -5.2017E-01 | 9.26788E-02 | 6.01068E-01 | -2.30388E-01 | -1.80203E-01 | -5.28204E-01 | 5.99525E-01 |
| 5 | -100 | -7.18267E-02 | 8.84632E-02 | 1.68945E-01 | -4.21206E-01 | 4.08468E-01 | 1.53861E-02 | -2.09721E-01 |
| 6 | -4.41241 | -5.47287E-01 | 6.92075E-01 | -5.53837E-01 | 2.00526E-01 | 1.30715E-01 | 1.72759E-01 | -3.37538E-01 |
| 7 | -1.31424 | -6.77227E-02 | 1.6442E-01 | -1.04269E-01 | 1.23988E-01 | 1.8982E-03 | -4.4274E-02 | 8.57958E-03 |
| 8 | -8212.99 | -9.73987E-02 | 4.7135E-02 | -1.12022E-02 | 1.01069E-03 | 2.90724E-04 | -6.09722E-05 | -3.43193E-06 |
| 9 | -1.46087 | -8.39283E-02 | 2.28579E-02 | -4.74492E-03 | 4.53985E-04 | -5.19948E-06 | -1.07951E-06 | -1.76875E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.56 | mm | 0.0525 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -40.49 | mm | 0.324 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.4 | mm | 0.0592 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
