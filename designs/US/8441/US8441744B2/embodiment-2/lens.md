# Miniature camera lens, 4 elements, 4.04 mm, f/2.8

- lens: US8441744B2/embodiment-2
- source: US8441744B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
4 elements and 8 aspheric surfaces. The focal length is 4.04 mm at f/2.8, with a half field of 35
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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.83973 | 0.729 | 1.544 / 55.9 | element 1, asphere |
| 3 | 25.9271 | 0.072 | air | asphere |
| 4 | -11.9903 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.6774 | 0.48 | air | asphere |
| 6 | -0.88637 | 0.481 | 1.632 / 23.4 | element 3, asphere |
| 7 | -1.66984 | 0.238 | air | asphere |
| 8 | 2.11091 | 1.287 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.77553 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.522 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.40603 | -2.21683E-02 | -3.33997E-02 | 1.29747E-01 | -4.33012E-01 | 1.95142E-01 | 1.43656E-01 | -3.27123E-01 |
| 3 | -1 | -4.60563E-01 | -5.48635E-02 | 5.26833E-01 | -3.28534E-01 | -1.98363E-01 | -9.44624E-02 | 1.96836E-01 |
| 4 | -1 | -5.10091E-01 | 1.33065E-01 | 6.24645E-01 | -2.98719E-01 | -1.80202E-01 | -5.28628E-01 | 5.97867E-01 |
| 5 | 9.78068 | -1.00923E-01 | 1.12764E-01 | 1.45161E-01 | -3.7837E-01 | 4.08465E-01 | 1.55717E-02 | -2.09382E-01 |
| 6 | -4.87651 | -5.83504E-01 | 6.21168E-01 | -5.37298E-01 | 3.21303E-01 | 1.30534E-01 | 1.71722E-01 | -3.40271E-01 |
| 7 | -0.392866 | -1.29127E-01 | 1.58917E-01 | -1.1061E-01 | 1.30544E-01 | -2.3729E-03 | -4.16965E-02 | 1.19048E-02 |
| 8 | -15.9594 | -1.24251E-01 | 4.14966E-02 | -1.08542E-02 | 1.57951E-03 | 3.00008E-04 | -9.97356E-05 | 6.35721E-06 |
| 9 | -1.59053 | -8.55988E-02 | 2.02452E-02 | -4.10423E-03 | 4.13079E-04 | -1.05699E-05 | -3.83272E-07 | -1.92842E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.0162 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.63 | mm | 0.077 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.92 | mm | 0.0314 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.63 | mm | 0.077 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
