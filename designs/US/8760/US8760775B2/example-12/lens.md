# Miniature camera lens, 5 elements, 3.72 mm, f/2.79

- lens: US8760775B2/example-12
- source: US8760775B2
- example: Example 12, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.72 mm
at f/2.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.79 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2092 | 0.4154 | 1.533914 / 55.89 | element 1, asphere |
| 2 | -56.5328 | 0.1 | air | asphere |
| 3 | -2.4297 | 0.3499 | 1.633506 / 23.63 | element 2, asphere |
| 4 | 271.5875 | 0.1238 | air | asphere |
| 5 | 2.8489 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 8.4654 | 0.6943 | air | asphere |
| 7 | 8.4586 | 0.4999 | 1.533914 / 55.89 | element 4, asphere |
| 8 | 1.0131 | 0.0999 | air | asphere |
| 9 | 0.9919 | 0.3998 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 1.3288 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.289314 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.77062 | -1.649693E-01 | 2.308941E+00 | -2.74853E+00 | -1.827123E+01 | 8.981809E+01 | -1.529078E+02 | 3.566399E+01 | 1.488723E+02 | 3.846606E+01 | -3.871134E+02 | 4.176656E+02 | -6.692732E+02 | 1.01114E+03 | -5.31772E+02 |
| 2 | 99 | -1.027575E-01 | 4.876298E-01 | -5.393148E-01 | -1.154791E+01 | 5.958228E+01 | -1.200216E+02 | 8.112183E+01 | 5.290707E+01 | -9.412747E+01 | 1.05728E+02 | -2.412053E+02 | 1.801828E+02 | 9.268369E+01 | -1.099693E+02 |
| 3 | -93.9839 | 1.341758E-01 | -1.769417E+00 | 3.547172E+00 | 3.919232E+00 | -2.128926E+01 | 1.538921E+01 | 3.693521E+01 | -7.584246E+01 | 7.190476E+01 | -9.979174E+01 | 1.104388E+02 | -9.558598E+00 | -6.221776E+01 | 2.785871E+01 |
| 4 | -91.56654 | 1.085215E-02 | -2.909028E-01 | 6.7869E-01 | 5.485272E-01 | -2.540507E+00 | 9.943509E+00 | -1.840351E+01 | 5.642586E+00 | 9.228114E+00 | 2.179554E+01 | -4.258061E+01 | 6.726425E+00 | 1.295094E+01 | -3.692581E+00 |
| 5 | -101 | -9.153486E-02 | 6.884405E-01 | -3.806616E+00 | 9.62057E+00 | -1.783673E+01 | 3.059755E+01 | -3.777835E+01 | 1.259497E+01 | 7.051507E+01 | -2.148982E+02 | 3.233754E+02 | -2.465023E+02 | 7.324457E+01 | 3.880077E-01 |
| 6 | -21.59157 | -3.83206E-02 | -3.232582E-02 | -1.409893E+00 | 5.96013E+00 | -2.126442E+01 | 5.272953E+01 | -6.031045E+01 | -2.222917E+01 | 1.18425E+02 | -3.128466E+01 | -1.816737E+02 | 2.349377E+02 | -1.120974E+02 | 1.835586E+01 |
| 7 | -31.71214 | -1.589255E-01 | 4.07978E-01 | -3.137454E+00 | 5.561195E+00 | -1.595098E+00 | -3.795642E+00 | -9.013408E+00 | 1.866781E+01 | 6.079469E+00 | -1.70441E+01 | -1.941642E+01 | 3.716485E+01 | -1.606917E+01 | 1.44872E+00 |
| 8 | -12.15832 | -5.430561E-01 | 1.664114E-01 | 1.083051E-01 | -4.140871E-01 | -4.146393E-02 | 6.956094E-01 | -3.203762E-01 | -3.182083E-01 | 1.77024E-01 | 1.26776E-01 | -1.794121E-02 | -9.873933E-02 | 5.168788E-02 | -7.180941E-03 |
| 9 | -10.359003 | -3.419356E-01 | -9.951604E-01 | 2.437005E-01 | 1.706766E+00 | 3.246712E-01 | -3.8258E+00 | 4.567384E+00 | -3.662177E+00 | 2.563702E+00 | -1.328371E+00 | 3.950436E-01 | -4.143013E-02 | -6.513651E-03 | 1.47454E-03 |
| 10 | -4.928518 | 8.49435E-03 | -1.468381E+00 | 1.747415E+00 | 1.798645E-01 | -9.693141E-01 | -6.052564E-02 | 4.469324E-01 | -1.101005E-02 | -1.191688E-01 | -1.06267E-02 | 4.266029E-02 | -1.280811E-02 | 3.185609E-04 | 2.226824E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.2893 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
