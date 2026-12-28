# Miniature camera lens, 4 elements, 2.03 mm, f/2.45

- lens: US9042037B2/embodiment-5
- source: US9042037B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.45
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.03 mm at f/2.45, with a half field
of 40.3 degrees.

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
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.147 | air | stop |
| 2 | 1.953 | 0.73 | 1.514 / 56.8 | element 1, asphere |
| 3 | -2.295 | 0.309 | air | asphere |
| 4 | -0.463 | 0.219 | 1.639 / 23.5 | element 2, asphere |
| 5 | -0.534 | 0.05 | air | asphere |
| 6 | 100 | 0.663 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.701 | 0.129 | air | asphere |
| 8 | -1.748 | 0.25 | 1.639 / 23.5 | element 4, asphere |
| 9 | 1.198 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.149 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.1229 | 2.326E-02 | -4.1825E-02 | -1.0872E+00 | 1.303E+00 | 3.0086E+00 | -1.5222E+01 | -3.1123E-01 |
| 3 | 6.7015 | -1.3349E-01 | -1.752E-01 | -2.9626E-02 | -9.5521E-01 | -8.4179E-01 | 2.9528E+00 | -1.1756E+00 |
| 4 | -1.8529 | 4.4275E-02 | -3.1466E-01 | -1.8184E+00 | 6.1054E+00 | -7.9656E+00 | 5.9807E-01 | 5.2618E+00 |
| 5 | -2.0679 | 8.2073E-01 | -2.2808E+00 | 2.2103E+00 | 2.5297E-01 | -1.2107E+00 | -3.754E-01 | 6.3727E-01 |
| 6 | -27.975 | 7.8629E-01 | -1.9165E+00 | 3.8898E+00 | -6.6294E+00 | 7.4159E+00 | -4.6871E+00 | 1.228E+00 |
| 7 | -3.3468 | 3.1592E-01 | 1.3736E+00 | -3.8762E+00 | 3.6345E+00 | -1.0688E+00 | -4.708E-01 | 2.869E-01 |
| 8 | -9.8833 | 1.4817E+00 | -3.5905E+00 | 4.6336E+00 | -4.0402E+00 | 1.852E+00 | -2.3855E-01 | -4.5854E-02 |
| 9 | -0.50799 | 1.1961E-01 | -9.7951E-01 | 1.2321E+00 | -9.0578E-01 | 3.9754E-01 | -9.4972E-02 | 9.3962E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 27.32 | mm | 0.219 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.08 | mm | 0.00864 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 26.9032): steep thin meniscus (printed 27.32, calc
  26.90), sensitive to 3-decimal radii.
