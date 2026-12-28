# Miniature camera lens, 4 elements, 5.37 mm, f/2.4

- lens: US10295789B2/embodiment-1
- source: US10295789B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.37
- f_number: 2.4
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 5.37 mm at f/2.4, with a
half field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.416 | air |  |
| 2 | infinity | -0.416 | air | stop |
| 3 | 1.547 | 1.09 | 1.535 / 55.6 | element 1, asphere |
| 4 | -99.879 | 0.051 | air | asphere |
| 5 | 71.179 | 0.373 | 1.65 / 21.4 | element 2, asphere |
| 6 | 2.782 | 1.404 | air | asphere |
| 7 | -11.182 | 0.651 | 1.65 / 21.4 | element 3, asphere |
| 8 | -3.721 | 0.317 | air | asphere |
| 9 | -2.315 | 0.297 | 1.535 / 55.6 | element 4, asphere |
| 10 | -27.619 | 0.458 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.2958 | 4.1799E-02 | 8.4701E-03 | 2.027E-03 | 1.2369E-03 | -9.2869E-04 | 1.5992E-03 |
| 4 | -243.04 | 1.4609E-02 | 1.6482E-02 | 2.5537E-03 | 2.1152E-02 | 1.1433E-02 | -1.2514E-03 |
| 5 | -480.61 | 3.746E-03 | 2.0168E-02 | -8.867E-03 | 2.2003E-02 | 2.191E-02 | -2.03E-02 |
| 6 | 1.5181 | 3.3652E-02 | 1.1652E-02 | 4.323E-02 | -2.4195E-02 | 1.2707E-02 | 1.1073E-02 |
| 7 | 62.834 | -5.4134E-02 | 3.0773E-02 | -9.2026E-02 | 6.1939E-02 | -2.4585E-02 | 2.2001E-03 |
| 8 | 4.1682 | -9.6327E-03 | 4.4991E-02 | -8.4343E-02 | 5.2727E-02 | -1.5837E-02 | 1.9988E-03 |
| 9 | 0.56459 | -1.7025E-02 | 4.8016E-02 | -5.8307E-02 | 3.8527E-02 | -1.1103E-02 | 1.2038E-03 |
| 10 | -320.04 | -5.3268E-02 | -1.0928E-03 | 7.4362E-03 | -2.5271E-03 | 2.8425E-04 | -7.5077E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.37 | mm | 0.0215 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.42 | mm | 0.0354 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.21 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.72 | mm | 0.0378 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -4.46368), `f_element3` (calculated 8.29453): printed
  element focal length is about 1% short of the value from the table's index (V=21.4 element,
  probably another wavelength or rounded index).
