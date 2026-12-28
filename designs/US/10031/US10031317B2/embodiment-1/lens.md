# Miniature camera lens, 3 elements, 6.2 mm, f/2.55

- lens: US10031317B2/embodiment-1
- source: US10031317B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 2.55
- half_field_deg: 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 6.2 mm at
f/2.55, with a half field of 17.1 degrees.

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
- Half field: 17.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.585 | air | stop |
| 2 | 1.525 | 0.727 | 1.535 / 55.7 | element 1, asphere |
| 3 | 13.991 | 0.112 | air | asphere |
| 4 | 11.28 | 0.908 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.214 | 1.187 | air | asphere |
| 6 | -2.163 | 0.726 | 1.65 / 21.4 | element 3, asphere |
| 7 | -2.636 | 0.5 | air | asphere |
| 8 | infinity | 0.32 | 1.517 / 64.2 |  |
| 9 | infinity | 1.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.82205 | 1.6956E-02 | 3.3935E-02 | -4.4661E-02 | 3.3323E-02 | -7.8128E-03 | 0 |
| 3 | 50.845 | 2.5999E-03 | -9.0941E-03 | 2.7311E-03 | 1.4068E-02 | -8.3165E-03 | 0 |
| 4 | 43.548 | 1.6154E-03 | 5.5083E-03 | -1.672E-02 | 2.6529E-02 | -1.3024E-02 | 0 |
| 5 | -63.22 | 7.1906E-01 | -2.4242E+00 | 6.9441E+00 | -1.1589E+01 | 1.032E+01 | -3.6147E+00 |
| 6 | 2.1877 | -2.8926E-02 | -6.1637E-02 | 1.5025E-01 | -1.7933E-01 | 8.9214E-02 | -2.5449E-04 |
| 7 | 0.33979 | -2.3707E-02 | -2.692E-02 | 3.6546E-02 | -2.9948E-02 | 1.1174E-02 | -1.5638E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.41 | mm | 0.0353 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -46.84 | mm | 0.375 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
