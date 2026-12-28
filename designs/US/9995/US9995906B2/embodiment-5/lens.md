# Miniature camera lens, 4 elements, 1.051 mm, f/1.8

- lens: US9995906B2/embodiment-5
- source: US9995906B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.051
- f_number: 1.8
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.051 mm at
f/1.8, with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.965973713 | 0.442 | 1.544 / 55.96 | element 1, asphere |
| 2 | -1.71074324 | 0.05 | air | asphere |
| 3 | infinity | 0.059 | air | stop |
| 4 | 1.12429586 | 0.423 | 1.544 / 55.96 | element 2, asphere |
| 5 | -0.911521218 | 0.124 | air | asphere |
| 6 | -0.239071444 | 0.175 | 1.642 / 22.46 | element 3, asphere |
| 7 | -0.478697848 | 0.054 | air | asphere |
| 8 | 0.390829208 | 0.244 | 1.544 / 55.96 | element 4, asphere |
| 9 | 0.732585852 | 0.136 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.08852 | 8.568405E-01 | -1.620753E+01 | 3.955326E+02 | -5.636089E+03 | 5.015077E+04 | -2.627618E+05 | 7.245452E+05 |
| 2 | -48.73929 | -1.970879E+00 | 9.97436E+01 | -2.750912E+03 | 3.732064E+04 | -2.600603E+05 | 9.227643E+05 | -2.134561E+06 |
| 4 | 3.967247 | 6.632219E-01 | -5.266896E+01 | 1.613177E+03 | -4.270512E+04 | 6.790383E+05 | -6.197433E+06 | 2.912419E+07 |
| 5 | -27.54165 | -4.4737E+00 | 3.724429E+01 | -4.908114E+02 | -4.444289E+02 | 4.144409E+04 | -2.576676E+05 | 5.267012E+05 |
| 6 | -3.925974 | -1.269221E+01 | 3.231947E+02 | -5.598602E+03 | 5.837568E+04 | -3.636804E+05 | 1.374371E+06 | -3.006163E+06 |
| 7 | -0.3576733 | -1.694933E+00 | 9.274356E+01 | -1.026806E+03 | 6.008212E+03 | -1.217443E+04 | -2.991741E+04 | 1.681686E+05 |
| 8 | -11.7502 | 3.411335E+00 | -5.548417E+01 | 5.379683E+02 | -3.908964E+03 | 1.970459E+04 | -6.374294E+04 | 1.168351E+05 |
| 9 | -34.51564 | 2.713018E+00 | -2.975852E+01 | 1.747728E+02 | -6.49497E+02 | 1.462177E+03 | -1.891709E+03 | 1.259258E+03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.701193E+05 | 1.874244E+01 |
| 2 | 5.176547E+06 | 0 |
| 4 | -5.535295E+07 | 0 |
| 5 | -1.326747E+05 | 0 |
| 6 | 3.050941E+06 | 0 |
| 7 | -1.9066E+05 | 0 |
| 8 | -9.146103E+04 | 0 |
| 9 | -3.228384E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0509 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.978 | mm | 0.12 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.995 | mm | 0.00796 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.034 | mm | 0.00827 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.228 | mm | 0.00982 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- The printed HAF = 34.002 deg contradicts the printed tan(HAF) = 0.9657; the half field is taken as
  44 deg.
