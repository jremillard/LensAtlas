# Miniature camera lens, 4 elements, 1.97 mm, f/2.06

- lens: US9316809B2/embodiment-1
- source: US9316809B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 2.06
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.97 mm at f/2.06, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.159 | air | stop |
| 2 | 0.75 | 0.408 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.169 | 0.154 | air | asphere |
| 4 | -2.612 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.708 | 0.273 | air | asphere |
| 6 | -1.934 | 0.2 | 1.64 / 23.3 | element 3, asphere |
| 7 | -3.901 | 0.03 | air | asphere |
| 8 | 0.714 | 0.327 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.644 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.212 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1513 | 2.1559E-01 | 2.7906E+00 | -3.0003E+01 | 1.7781E+02 | -5.1385E+02 | 5.3147E+02 | 0 |
| 3 | -88.034 | 1.0481E+00 | -1.5824E+01 | 1.5625E+02 | -1.1705E+03 | 4.4617E+03 | -6.833E+03 | 0 |
| 4 | -15.557 | -5.2074E-01 | -1.4289E+01 | 1.8341E+02 | -1.551E+03 | 6.7866E+03 | -1.1151E+04 | 0 |
| 5 | -19.63 | -8.0509E-02 | -9.16E+00 | 8.0957E+01 | -4.0631E+02 | 1.1906E+03 | -1.0393E+03 | 0 |
| 6 | -82.701 | 1.8731E+00 | -1.848E+01 | 1.2379E+02 | -6.8441E+02 | 2.3085E+03 | -4.2996E+03 | 3.3215E+03 |
| 7 | -3.9456 | 1.7226E-01 | 4.804E+00 | -3.6457E+01 | 1.0829E+02 | -1.7997E+02 | 1.6462E+02 | -6.3594E+01 |
| 8 | -10.543 | -1.7679E+00 | 4.1496E+00 | -7.5147E+00 | 1.1079E+01 | -1.0597E+01 | 5.5149E+00 | -1.1819E+00 |
| 9 | -3.8582 | -1.5882E+00 | 4.1663E+00 | -8.4526E+00 | 1.0955E+01 | -8.3515E+00 | 3.3893E+00 | -5.6217E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.91 | mm | 0.0153 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -587.87 | mm | 4.7 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.24 | mm | 0.0499 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.91 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -615.67): nearly powerless element (f2 -587.87);
  rounded table values give -615.7.
- **Doubtful value** `f_element4` (calculated 18.6951): meniscus (R 0.714/0.644) very sensitive to
  rounding; the table gives 18.70 against 18.91.
