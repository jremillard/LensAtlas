# Wide-angle lens, 5 elements, 1.87 mm, f/2.24

- lens: US12000991B2/embodiment-4
- source: US12000991B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.87
- f_number: 2.24
- half_field_deg: 57.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 1.87 mm at f/2.24, with a half field of 57.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -206.9965 | 0.391 | 1.544 / 56 | element 1, asphere |
| 2 | 1.0691 | 0.531 | air | asphere |
| 3 | 1.0874 | 0.905 | 1.566 / 37.4 | element 2, asphere |
| 4 | 2.0933 | 0.164 | air | asphere |
| 5 | infinity | 0.021 | air | stop |
| 6 | 2.9624 | 0.663 | 1.507 / 70.5 | element 3, asphere |
| 7 | -1.3693 | 0.131 | air | asphere |
| 8 | infinity | 0.243 | air |  |
| 9 | 10.8004 | 0.28 | 1.679 / 18.4 | element 4, asphere |
| 10 | 1.6229 | 0.236 | air | asphere |
| 11 | 0.9198 | 0.832 | 1.544 / 56 | element 5, asphere |
| 12 | 1.8849 | 0.5 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 2.65766E-02 | 3.71475E-03 | -6.86938E-03 | 3.13749E-03 | -7.37748E-04 | 9.03879E-05 | -4.4627E-06 |
| 2 | -0.855313 | -1.26447E-01 | 4.69931E-03 | 1.51468E-01 | -3.13601E-01 | 2.8222E-01 | -1.32749E-01 | 3.21006E-02 |
| 3 | -2.57752 | 3.14532E-03 | -3.50405E-02 | -2.54212E-01 | 3.44112E-01 | -1.51142E-01 | 2.19093E-02 | 0 |
| 4 | 9.21864 | -4.26146E-02 | -1.16666E-01 | 2.9483E-01 | 5.32281E-01 | -2.08194E-01 | 0 | 0 |
| 6 | -5.23172 | -1.67147E-03 | 2.29377E-01 | -2.21243E+00 | 7.81291E+00 | -1.61463E+01 | 1.25673E+01 | 0 |
| 7 | 1.93289 | -5.01038E-02 | -1.15033E+00 | 8.76407E+00 | -3.68796E+01 | 8.62349E+01 | -1.04997E+02 | 5.24122E+01 |
| 9 | 0 | -1.13848E+00 | 5.32136E+00 | -2.57742E+01 | 8.75465E+01 | -2.12549E+02 | 3.40712E+02 | -3.27062E+02 |
| 10 | -56.0081 | -6.08627E-01 | 1.61143E+00 | -3.17856E+00 | 3.76522E+00 | -2.65724E+00 | 1.01881E+00 | -1.59933E-01 |
| 11 | -7.39328 | -1.15825E-01 | 1.33999E-01 | -8.22634E-02 | 2.66329E-02 | -3.547E-03 | -3.42591E-04 | 1.79118E-04 |
| 12 | -1.14056 | -1.67666E-01 | 7.54275E-02 | -1.20062E-02 | -4.68719E-03 | 2.63707E-03 | -4.84804E-04 | 2.62545E-05 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | -3.11528E-03 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 |
| 9 | 1.54009E+02 | -2.01156E+01 | 0 |
| 10 | 0 | 0 | 0 |
| 11 | -2.17607E-05 | 8.91829E-07 | 0 |
| 12 | 3.09592E-06 | -4.71231E-07 | 1.71991E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.95 | mm | 0.0156 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.85 | mm | 0.0228 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
