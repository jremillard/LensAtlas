# Miniature camera lens, 5 elements, 2.35 mm, f/1.85

- lens: US9250420B2/embodiment-2
- source: US9250420B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.35
- f_number: 1.85
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.35 mm at f/1.85, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.066 | air | stop |
| 2 | 1.355 | 0.22 | 1.64 / 23.3 | element 1, asphere |
| 3 | 1.245 | 0.107 | air | asphere |
| 4 | infinity | -0.021 | air |  |
| 5 | 5.525 | 0.426 | 1.544 / 55.9 | element 2, asphere |
| 6 | -1.367 | 0.03 | air | asphere |
| 7 | 1.743 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 8 | 1.151 | 0.508 | air | asphere |
| 9 | -1.039 | 0.467 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.643 | 0.03 | air | asphere |
| 11 | 1.519 | 0.387 | 1.64 / 23.3 | element 5, asphere |
| 12 | 0.728 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.2204 | -1.6781E-02 | -2.1924E-01 | -2.8728E+00 | 6.5278E+00 | -5.8941E+00 | 0 | 0 |
| 3 | -2.1701 | 9.9646E-03 | -4.2942E-01 | -1.617E+00 | 2.3954E+00 | -1.6654E+00 | 0 | 0 |
| 5 | -59.227 | 2.0008E-01 | 1.2686E-01 | -8.422E-01 | 1.2144E+00 | 1.3747E+00 | -3.0894E+00 | 0 |
| 6 | -8.2015 | -2.3417E-01 | -2.589E+00 | 2.7566E+01 | -1.2839E+02 | 3.1989E+02 | -3.8998E+02 | 1.8214E+02 |
| 7 | -6.9287 | -2.0727E-01 | 3.8683E-02 | 2.6987E-01 | -2.2462E+00 | 5.9837E+00 | -5.1797E+00 | 0 |
| 8 | -1.2159 | -3.2675E-01 | 4.7764E-01 | -1.346E+00 | 2.5029E+00 | -2.2353E+00 | 6.7481E-01 | 0 |
| 9 | -2.6049 | 8.2421E-03 | -3.0732E-01 | 1.4376E+00 | -4.0246E-01 | -2.8297E+00 | 3.669E+00 | -1.444E+00 |
| 10 | -1.4619 | 3.0612E-01 | -1.0324E+00 | 1.7225E+00 | -9.9991E-01 | 1.8866E-01 | -1.6969E-02 | 9.5685E-03 |
| 11 | -2.4926 | -3.4755E-01 | 3.7877E-01 | -2.7077E-01 | 1.2162E-01 | -3.2421E-02 | 4.6633E-03 | -2.7843E-04 |
| 12 | -5.7416 | -1.4344E-01 | 1.1701E-01 | -6.3879E-02 | 2.023E-02 | -3.5023E-03 | 2.8971E-04 | -8.1298E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.0094 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -107.37 | mm | 0.859 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.06 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.29 | mm | 0.0503 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.71 | mm | 0.0217 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -109.163): weak meniscus (R 1.355/1.245); the rounded
  table values give -109.16 against -107.37.
