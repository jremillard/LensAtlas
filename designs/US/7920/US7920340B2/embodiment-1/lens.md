# Miniature camera lens, 4 elements, 6.26 mm, f/2.85

- lens: US7920340B2/embodiment-1
- source: US7920340B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 2.85
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 6.26 mm at f/2.85,
with a half field of 31.1 degrees.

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
- Half field: 31.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.31 | air | stop |
| 2 | 1.86996 | 0.986 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.3848 | 0.05 | air | asphere |
| 4 | -6.9491 | 0.357 | 1.632 / 23.4 | element 2, asphere |
| 5 | 7.9952 | 0.81 | air | asphere |
| 6 | -1.79686 | 1.656 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.72197 | 0.65 | air | asphere |
| 8 | 22.5067 | 0.64 | 1.53 / 55.8 | element 4, asphere |
| 9 | 2.86397 | 0.78 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.83 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.266615 | 3.22568E-03 | -1.7728E-02 | 1.86986E-02 | -1.62027E-02 | 0 | 0 | 0 |
| 3 | -151.624 | -4.19545E-02 | -1.4719E-02 | 3.32872E-03 | -3.34897E-03 | 0 | 0 | 0 |
| 4 | -114.659 | 2.34538E-02 | -4.55841E-03 | 7.1529E-03 | 1.87828E-03 | 0 | 0 | 0 |
| 5 | 37.5434 | 7.334E-02 | 9.16553E-03 | -9.71964E-03 | 2.45689E-02 | 0 | 0 | 0 |
| 6 | -1.2175 | -5.7496E-02 | -1.38256E-02 | -4.04019E-03 | 3.34425E-03 | -9.08575E-04 | -2.20823E-04 | 6.81756E-05 |
| 7 | -0.804145 | 1.50268E-02 | -3.51815E-03 | 8.23217E-04 | 1.11401E-04 | 3.01279E-05 | -2.93242E-06 | -2.4344E-06 |
| 8 | -2264.37 | -2.20145E-02 | 3.9353E-03 | -1.45084E-04 | -1.45051E-05 | 4.22885E-07 | 1.74396E-07 | -1.39109E-08 |
| 9 | -11.8463 | -1.94216E-02 | 2.46065E-03 | -2.4701E-04 | 1.20212E-05 | 3.24679E-07 | -2.11767E-08 | -1.96548E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.83 | mm | 0.0466 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.26 | mm | 0.0501 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
