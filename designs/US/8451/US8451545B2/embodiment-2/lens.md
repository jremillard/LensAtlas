# Miniature camera lens, 5 elements, 4.35 mm, f/2.85

- lens: US8451545B2/embodiment-2
- source: US8451545B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2.85
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.35 mm at f/2.85, with a
half field of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.727753 | 0.541 | 1.535 / 56.3 | element 1, asphere |
| 2 | 15.933402 | 0.035 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 3.249075 | 0.286 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.761559 | 0.458 | air | asphere |
| 6 | 24.574178 | 0.43 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.473051 | 0.62 | air | asphere |
| 8 | -8.716875 | 1.184 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.781277 | 0.179 | air | asphere |
| 10 | -1.067128 | 0.317 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.828325 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.862368 | -1.3249E-02 | 5.88593E-04 | 3.42438E-02 | -7.43772E-02 | 7.09448E-02 | -7.92872E-03 |
| 2 | 5.03972 | -5.46477E-02 | 1.24941E-01 | 1.21832E-01 | -2.35714E-01 | -4.32324E-01 | 8.6394E-01 |
| 4 | 1.34511 | -2.06567E-01 | 3.2376E-01 | -1.65624E-01 | -3.21678E-01 | 4.45872E-01 | -4.62328E-02 |
| 5 | 2.07894 | -2.11677E-01 | 2.0688E-01 | -2.09507E-01 | 3.69034E-02 | -1.8813E-02 | 2.34558E-02 |
| 6 | -1 | -7.40816E-02 | 6.85023E-03 | 5.65475E-02 | -3.50569E-02 | 1.9861E-02 | -4.6046E-03 |
| 7 | 0.947271 | -8.43459E-02 | 1.71494E-02 | -7.09279E-03 | 1.3066E-02 | 1.22688E-03 | 5.57775E-05 |
| 8 | 28.0851 | -9.6518E-02 | 2.19387E-02 | -2.08083E-02 | -1.35422E-04 | 1.0271E-03 | 4.81718E-05 |
| 9 | -3.9516 | -7.62128E-02 | 3.1147E-02 | -1.27134E-02 | 7.65966E-04 | 4.85624E-04 | -2.40581E-05 |
| 10 | -10.3679 | -4.05789E-02 | 3.18188E-03 | 1.7122E-03 | -2.1595E-04 | 9.12256E-06 | -1.12423E-06 |
| 11 | -10.1984 | -3.56431E-02 | 5.43609E-03 | -8.10968E-04 | 2.8394E-05 | 5.43291E-06 | -2.92442E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.58 | mm | 0.0286 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.41 | mm | 0.0513 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.63 | mm | 0.093 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.21 | mm | 0.00968 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
