# Miniature camera lens, 4 elements, 4.55 mm, f/2.45

- lens: US11442256B2/embodiment-8
- source: US11442256B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.55
- f_number: 2.45
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 4.55 mm at f/2.45, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.254 | air | stop |
| 2 | 1.321 | 0.879 | 1.544 / 56 | element 1, asphere |
| 3 | -4.802 | 0.11 | air | asphere |
| 4 | -12.221 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.998 | 0.579 | air | asphere |
| 6 | infinity | 0.885 | air |  |
| 7 | -5.612 | 0.403 | 1.669 / 19.4 | element 3, asphere |
| 8 | -2.349 | 0.09 | air | asphere |
| 9 | -1.254 | 0.28 | 1.544 / 56 | element 4, asphere |
| 10 | -4.501 | 0.3 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.5699 | 1.3117E-01 | -3.1214E-02 | 5.2934E-02 | -9.0815E-02 | 9.7059E-02 | -4.723E-02 |
| 3 | -35.008 | 2.6422E-02 | -4.6181E-04 | -6.8374E-02 | 4.4541E-02 | -9.1953E-03 | -4.1312E-03 |
| 4 | 50 | 2.4352E-02 | 8.8743E-02 | -2.595E-01 | 2.587E-01 | -3.7371E-02 | -2.8482E-02 |
| 5 | -1.69 | 6.398E-02 | 5.2262E-03 | 9.1701E-01 | -3.2478E+00 | 5.4642E+00 | -3.0289E+00 |
| 7 | 22.773 | -2.2516E-01 | 2.0426E-01 | -2.7269E+00 | 7.521E+00 | -9.9472E+00 | 5.1074E+00 |
| 8 | -0.80955 | -3.0582E-01 | 8.8705E-01 | -3.6367E+00 | 7.1225E+00 | -6.9299E+00 | 2.5955E+00 |
| 9 | 0.27577 | -3.0348E-01 | 2.1746E+00 | -5.5635E+00 | 8.3036E+00 | -6.7944E+00 | 2.2318E+00 |
| 10 | 6.0428 | -2.354E-01 | 8.2656E-01 | -1.3438E+00 | 1.119E+00 | -5.0428E-01 | 9.3509E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.55 | mm | 0.0182 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.67 | mm | 0.0214 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.75 | mm | 0.046 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
