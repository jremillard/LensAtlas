# Miniature camera lens, 4 elements, 1.45 mm, f/2.04

- lens: US8922914B2/embodiment-1
- source: US8922914B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.45
- f_number: 2.04
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.45 mm at f/2.04, with a half field
of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.029 | air | stop |
| 2 | 1.199 | 0.352 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.621 | 0.123 | air | asphere |
| 4 | -6.81 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.899 | 0.087 | air | asphere |
| 6 | -0.8 | 0.373 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.361 | 0.025 | air | asphere |
| 8 | 0.666 | 0.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.315 | 0.4 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.859 | -1.6876E-01 | -3.1097E+00 | 1.5953E+01 | -1.3186E+02 | 0 | 0 | 0 |
| 3 | 55.692 | -1.848E+00 | -2.2105E+00 | 1.4446E+01 | -3.3285E+01 | 0 | 0 | 0 |
| 4 | 16.995 | -3.2421E+00 | -1.2154E+01 | 6.9511E+01 | 6.3727E+01 | -4.4086E+02 | 0 | 0 |
| 5 | -44.3 | -5.3216E-02 | -1.0599E+01 | 5.1286E+01 | -1.0342E+02 | 5.4141E+01 | 0 | 0 |
| 6 | 0.68903 | 3.1014E+00 | -3.1879E+00 | -1.2125E+02 | 1.0565E+03 | -3.661E+03 | 6.0601E+03 | -3.9956E+03 |
| 7 | -3.9294 | -2.757E+00 | 1.055E+01 | 1.1309E+01 | -4.4497E+02 | 2.2991E+03 | -4.4517E+03 | 2.9152E+03 |
| 8 | -2.875 | -2.1465E+00 | 7.9566E+00 | -3.4378E+01 | 1.0607E+02 | -1.9155E+02 | 1.8003E+02 | -6.763E+01 |
| 9 | -4.2314 | -7.7737E-01 | 7.3126E-01 | -3.5669E-01 | 2.5075E-01 | -7.3466E-01 | 5.7981E-01 | -9.2855E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.45 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.15 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.93 | mm | 0.00744 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
