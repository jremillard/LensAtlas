# Infrared lens, 5 elements, 1.04 mm, f/1.41

- lens: US12429670B2/embodiment-7
- source: US12429670B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.04
- f_number: 1.41
- half_field_deg: 62.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 1.04 mm
at f/1.41, with a half field of 62.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.7697 | 0.35 | 1.536 / 56.1 | element 1, asphere |
| 2 | 13.7475 | 0.832 | air | asphere |
| 3 | infinity | 0.071 | air | stop |
| 4 | -4.5699 | 0.65 | 1.616 / 23.5 | element 2, asphere |
| 5 | -6.0435 | 0.065 | air | asphere |
| 6 | infinity | 0.05 | air |  |
| 7 | 1.6031 | 0.529 | 1.616 / 23.5 | element 3, asphere |
| 8 | -2.0726 | 0.162 | air | asphere |
| 9 | -0.6701 | 0.75 | 1.535 / 56 | element 4, asphere |
| 10 | -1.0221 | 0.05 | air | asphere |
| 11 | 1.615 | 1.094 | 1.634 / 20.4 | element 5, asphere |
| 12 | 5.1626 | 0.482 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.319 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -25.192 | 3.066784E-01 | -3.3953107E-01 | 2.8223631E-01 | -1.6211147E-01 | 6.1920139E-02 | -1.5188156E-02 | 2.2253696E-03 |
| 2 | 0 | 8.2347509E-01 | -1.138532E+00 | 1.0846953E+00 | -1.371329E-01 | -8.1648813E-01 | 6.7599098E-01 | -1.6068397E-01 |
| 4 | 0 | -3.0173849E-02 | -5.4826696E+00 | 8.7039741E+01 | -7.9597946E+02 | 4.2652308E+03 | -1.3079779E+04 | 2.0895469E+04 |
| 5 | 0 | -7.9877285E-01 | 9.658789E-01 | -2.3252717E-01 | -2.8828457E+00 | 1.2790807E+01 | -2.4766471E+01 | 2.1373514E+01 |
| 7 | 0 | -6.7397257E-01 | 1.5099633E+00 | -8.0465214E+00 | 2.4377046E+01 | -4.0083799E+01 | 3.8758918E+01 | -2.2241652E+01 |
| 8 | -40.4127 | -1.0919197E-01 | 3.4003288E+00 | -1.3600945E+01 | 2.6953231E+01 | -3.201513E+01 | 2.3758394E+01 | -1.0822447E+01 |
| 9 | -1 | 1.2390351E+00 | 7.9503335E-01 | -6.0744547E+00 | 1.0448122E+01 | -8.843775E+00 | 3.1164777E+00 | 7.2240893E-01 |
| 10 | -1 | 5.1110998E-01 | -1.0282144E+00 | 1.7500556E+00 | -2.4745948E+00 | 2.8315828E+00 | -2.2042219E+00 | 1.025264E+00 |
| 11 | 0 | 1.737035E-01 | -9.457273E-01 | 2.0222481E+00 | -2.8717991E+00 | 2.5965067E+00 | -1.3103736E+00 | 1.4236676E-01 |
| 12 | -1 | -1.216112E-01 | 4.2097922E-01 | -9.5696271E-01 | 1.4407174E+00 | -1.540773E+00 | 1.1926031E+00 | -6.5733234E-01 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 1 | -1.633499E-04 | 3.4805985E-06 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 4 | -1.3188568E+04 | 0 | 0 | 0 |
| 5 | -6.6889808E+00 | 0 | 0 | 0 |
| 7 | 7.0361224E+00 | -9.4657766E-01 | 0 | 0 |
| 8 | 2.814883E+00 | -3.485247E-01 | 1.0981898E-02 | 0 |
| 9 | -1.0899832E+00 | 3.8038421E-01 | -4.7045559E-02 | 0 |
| 10 | -2.5176009E-01 | 2.3866063E-02 | 3.9053282E-04 | 0 |
| 11 | 2.4157568E-01 | -1.5265006E-01 | 3.8518524E-02 | -3.7125085E-03 |
| 12 | 2.4798296E-01 | -6.027597E-02 | 8.46263E-03 | -5.2011406E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -36.57 | mm | 0.293 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.14 | mm | 0.113 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
