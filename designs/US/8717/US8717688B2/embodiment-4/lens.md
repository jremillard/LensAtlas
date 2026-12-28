# Miniature camera lens, 5 elements, 3.12 mm, f/2.6

- lens: US8717688B2/embodiment-4
- source: US8717688B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 2.6
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.12 mm at f/2.6, with a half field
of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.092 | air | stop |
| 2 | 1.308 | 0.503 | 1.544 / 55.9 | element 1, asphere |
| 3 | 91.718 | 0.18 | air | asphere |
| 4 | -2.046 | 0.27 | 1.64 / 23.3 | element 2, asphere |
| 5 | 62.469 | 0.142 | air | asphere |
| 6 | 2.049 | 0.337 | 1.544 / 55.9 | element 3, asphere |
| 7 | -97.244 | 0.406 | air | asphere |
| 8 | -0.964 | 0.347 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.104 | 0.216 | air | asphere |
| 10 | 1.462 | 0.542 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.955 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.3319 | 2.9657E-02 | 1.8348E-01 | -1.2411E+00 | 2.9389E+00 | -4.0864E+00 | 1.3268E+00 |
| 3 | -1 | -1.2376E-01 | -2.7082E-01 | 2.4838E-01 | -1.433E+00 | 2.2039E+00 | -1.1185E+00 |
| 4 | -2.0112 | 5.1148E-02 | 7.4429E-02 | -7.2664E-01 | 9.2314E-01 | 7.3527E-01 | -7.7137E-01 |
| 5 | -81.743 | -2.8471E-02 | 5.6726E-01 | -8.4008E-01 | -3.9804E-02 | 1.7698E+00 | -1.236E+00 |
| 6 | -9.7232 | -2.1412E-01 | 4.35E-01 | -1.6862E+00 | 4.0798E+00 | -7.1345E+00 | 4.1876E+00 |
| 7 | -18.682 | -8.1277E-02 | -3.644E-01 | 1.1896E+00 | -1.8819E+00 | 9.7163E-01 | 5.1061E-02 |
| 8 | -1.4199 | 9.5851E-03 | -4.1453E-01 | 5.23E-01 | 9.5505E-01 | -1.4917E+00 | 5.0424E-01 |
| 9 | -2.7935 | -3.0821E-01 | 5.5005E-01 | -9.776E-01 | 1.3893E+00 | -9.0367E-01 | 2.0503E-01 |
| 10 | -17.262 | -1.6787E-01 | 2.6822E-05 | 9.0769E-02 | -8.8962E-02 | 3.4929E-02 | -4.7021E-03 |
| 11 | -4.9475 | -1.7017E-01 | 1.3083E-01 | -8.3368E-02 | 3.2082E-02 | -7.1373E-03 | 6.8712E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0125 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.09 | mm | 0.0247 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -113.27 | mm | 0.906 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.2 | mm | 0.0656 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -110.273): nearly powerless element, the rounded radii
  give -110.27 instead of -113.27.
