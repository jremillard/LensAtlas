# Miniature camera lens, 4 elements, 4.28 mm, f/2.85

- lens: US8441744B2/embodiment-6
- source: US8441744B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.85
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
4 elements and 8 aspheric surfaces. The focal length is 4.28 mm at f/2.85, with a half field of 33.3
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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.124 | air | stop |
| 2 | 1.61447 | 0.604 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.3061 | 0.05 | air | asphere |
| 4 | 6.3956 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 5 | 47.3934 | 0.621 | air | asphere |
| 6 | -0.94731 | 0.401 | 1.632 / 23.4 | element 3, asphere |
| 7 | -1.34969 | 0.401 | air | asphere |
| 8 | 2.59443 | 1.07 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.13122 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.414 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.35102 | -2.06513E-02 | -2.05216E-02 | 1.07983E-01 | -4.78369E-01 | 1.9339E-01 | 1.39943E-01 | -3.32217E-01 |
| 3 | -1 | -5.21844E-01 | -2.86916E-02 | 5.90663E-01 | -3.96454E-01 | -1.98789E-01 | -9.49336E-02 | 1.9685E-01 |
| 4 | -1 | -4.95537E-01 | 1.1824E-01 | 6.02079E-01 | -2.07234E-01 | -1.80119E-01 | -5.28239E-01 | 5.99525E-01 |
| 5 | 10 | -5.05792E-02 | 9.32459E-02 | 1.06922E-01 | -4.27892E-01 | 4.08541E-01 | 1.53861E-02 | -2.09721E-01 |
| 6 | -5.08322 | -6.008E-01 | 6.16625E-01 | -5.74393E-01 | 2.85017E-01 | 1.30774E-01 | 1.72731E-01 | -3.37538E-01 |
| 7 | -0.654123 | -1.07435E-01 | 1.50357E-01 | -1.07933E-01 | 1.36988E-01 | 1.45297E-03 | -4.14221E-02 | 1.04626E-02 |
| 8 | -29.6752 | -1.12197E-01 | 4.24188E-02 | -1.21945E-02 | 1.07456E-03 | 3.05246E-04 | -3.59234E-05 | -1.60375E-06 |
| 9 | -11.4591 | -6.43889E-02 | 1.76053E-02 | -4.52218E-03 | 4.81208E-04 | -3.95752E-06 | -4.08105E-07 | -4.72349E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.03 | mm | 0.0322 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.55 | mm | 0.108 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.19 | mm | 0.0655 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -117.95 | mm | 0.944 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
