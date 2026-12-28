# Miniature camera lens, 5 elements, 3.75 mm, f/2.4

- lens: US8964308B2/embodiment-7
- source: US8964308B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.4
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.75 mm at f/2.4, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.031 | air | stop |
| 2 | 3.424 | 0.619 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.976 | 0.217 | air | asphere |
| 4 | -8.277 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.404 | 0.379 | air | asphere |
| 6 | -18.731 | 0.452 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.224 | 0.415 | air | asphere |
| 8 | -0.801 | 0.34 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.152 | 0.089 | air | asphere |
| 10 | 1.569 | 1.051 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.319 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.1913 | -4.2494E-02 | -5.5489E-02 | 2.7583E-03 | -6.826E-02 | 6.9128E-02 | -6.004E-02 | 0 |
| 3 | -19.37 | -1.643E-01 | 5.759E-02 | -2.9122E-02 | -5.0334E-02 | 2.7865E-02 | -7.128E-03 | 0 |
| 4 | 2.8254 | -7.8104E-02 | 1.21E-01 | 1.8554E-02 | -1.1059E-01 | 4.1729E-02 | 4.1112E-03 | 0 |
| 5 | -63.507 | -3.1518E-02 | -1.0831E-02 | 1.7188E-01 | -2.4352E-01 | 1.5472E-01 | -4.5978E-02 | 0 |
| 6 | 3 | -1.1426E-01 | -6.7617E-02 | -4.336E-03 | 1.5973E-02 | 1.9763E-02 | 5.9987E-02 | -4.7271E-02 |
| 7 | 1.3861 | -4.3169E-02 | -4.8594E-02 | 1.1998E-02 | 2.5989E-02 | -3.312E-03 | 6.8122E-04 | -9.425E-04 |
| 8 | -3.8793 | -6.0973E-02 | -2.3102E-02 | 1.1995E-01 | -4.7757E-02 | -7.1984E-03 | 2.8829E-03 | 6.6064E-04 |
| 9 | -0.69387 | 1.2809E-01 | -4.2408E-02 | 2.1906E-02 | 9.889E-03 | -3.0537E-03 | -2.5274E-03 | 8.0224E-04 |
| 10 | -12.201 | -1.2309E-01 | 5.5953E-02 | -4.0877E-02 | 2.129E-02 | -5.8536E-03 | 8.2481E-04 | -4.8729E-05 |
| 11 | -5.2857 | -5.2254E-02 | 2.0984E-02 | -8.5601E-03 | 2.3446E-03 | -3.9493E-04 | 3.6309E-05 | -1.3944E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.08 | mm | 0.0406 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.59 | mm | 0.0367 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.59 | mm | 0.0527 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 31.73 | mm | 0.254 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
