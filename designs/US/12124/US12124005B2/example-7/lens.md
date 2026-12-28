# Miniature camera lens, 5 elements, 6.17 mm, f/2.4

- lens: US12124005B2/example-7
- source: US12124005B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.17
- f_number: 2.4
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 6.17 mm at f/2.4, with a half field of 20.2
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
- Half field: 20.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.697 | air | stop |
| 2 | 1.4807 | 0.9342 | 1.544 / 56.44 | element 1, asphere |
| 3 | 13.4965 | 0.187 | air | asphere |
| 4 | 3.7151 | 0.205 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.7826 | 0.2992 | air | asphere |
| 6 | 5.6522 | 0.222 | 1.535 / 55.69 | element 3, asphere |
| 7 | 3.971 | 1.5733 | air | asphere |
| 8 | -3.4172 | 0.25 | 1.544 / 56.44 | element 4, asphere |
| 9 | 26.0682 | 0.1632 | air | asphere |
| 10 | -11.6629 | 0.656 | 1.671 / 19.24 | element 5, asphere |
| 11 | -5.4731 | 0.2834 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3677 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.006268441 | -2.363215E-03 | -2.213605E-02 | 1.16223E-01 | -3.868515E-01 | 7.119788E-01 | -7.373618E-01 | 4.304463E-01 |
| 3 | 0 | -6.600476E-02 | 2.185304E-01 | -6.96604E-01 | 2.353081E+00 | -4.742227E+00 | 5.491443E+00 | -3.670779E+00 |
| 4 | 5.549858 | -3.014992E-01 | 7.79375E-01 | -1.648895E+00 | 6.485916E+00 | -1.905059E+01 | 3.167053E+01 | -2.989168E+01 |
| 5 | 2.350703 | -3.501675E-01 | 1.094514E+00 | -3.578203E+00 | 1.722686E+01 | -5.534939E+01 | 1.03112E+02 | -1.103154E+02 |
| 6 | 6.097408 | -1.053709E-02 | 3.477844E-01 | -3.574272E-01 | 4.81067E+00 | -3.183513E+01 | 1.012744E+02 | -1.731941E+02 |
| 7 | 3.04042 | 9.184195E-02 | 3.840731E-01 | -2.423122E+00 | 1.874796E+01 | -8.882694E+01 | 2.522336E+02 | -4.215224E+02 |
| 8 | 3.145283 | -1.228625E-01 | -9.591628E-02 | 6.326247E-02 | 6.179794E-01 | -1.48751E+00 | 1.531743E+00 | -8.270083E-01 |
| 9 | 0 | -1.70203E-02 | -4.326065E-01 | 7.262735E-01 | -4.953021E-01 | 2.932299E-02 | 1.547638E-01 | -9.159961E-02 |
| 10 | 31 | 7.415417E-02 | -3.075162E-01 | 4.617728E-01 | -3.570687E-01 | 1.390269E-01 | -1.917902E-02 | -3.595994E-03 |
| 11 | -0.9189326 | -2.034423E-02 | -7.016865E-02 | 1.445714E-01 | -1.516224E-01 | 9.914171E-02 | -4.184919E-02 | 1.095914E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.317356E-01 | 1.628408E-02 |
| 3 | 1.322534E+00 | -1.99288E-01 |
| 4 | 1.509936E+01 | -3.179211E+00 |
| 5 | 6.235532E+01 | -1.398134E+01 |
| 6 | 1.533887E+02 | -5.518828E+01 |
| 7 | 3.818238E+02 | -1.443346E+02 |
| 8 | 2.304152E-01 | -2.623522E-02 |
| 9 | 2.170119E-02 | -1.917541E-03 |
| 10 | 1.467942E-03 | -1.321233E-04 |
| 11 | -1.599506E-03 | 9.866031E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0247 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.2 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
