# Miniature camera lens, 5 elements, 6.16 mm, f/2.4

- lens: US12124005B2/example-8
- source: US12124005B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.16
- f_number: 2.4
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 6.16 mm at f/2.4, with a half field of 20.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5433 | 0.9865 | 1.544 / 56.44 | element 1, asphere |
| 2 | 26.2273 | 0.1562 | air | asphere |
| 3 | 3.9384 | 0.205 | 1.671 / 19.24 | element 2, asphere |
| 4 | 1.793 | 0.3034 | air | asphere |
| 5 | 2.9661 | 0.222 | 1.535 / 55.69 | element 3, asphere |
| 6 | 2.4571 | 0.1853 | air | asphere |
| 7 | infinity | 1.4554 | air | stop |
| 8 | -3.3948 | 0.25 | 1.544 / 56.44 | element 4, asphere |
| 9 | 48.3883 | 0.11 | air | asphere |
| 10 | -8.5274 | 0.5616 | 1.671 / 19.24 | element 5, asphere |
| 11 | -5.1648 | 0.5995 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1033 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.03740362 | -3.027004E-03 | -6.77184E-03 | 1.819047E-02 | -3.0678E-02 | 2.407737E-02 | -3.446986E-03 | -8.479044E-03 |
| 2 | 0 | -8.683765E-02 | 3.5445E-01 | -7.384233E-01 | 1.191767E+00 | -1.434288E+00 | 1.189132E+00 | -6.330174E-01 |
| 3 | 6.202064 | -3.433562E-01 | 1.065316E+00 | -1.753914E+00 | 2.46301E+00 | -3.916029E+00 | 5.483634E+00 | -5.073583E+00 |
| 4 | 2.028706 | -3.634562E-01 | 1.128413E+00 | -2.069793E+00 | 7.248155E+00 | -2.886346E+01 | 6.877776E+01 | -9.215604E+01 |
| 5 | 6.382751 | 4.081874E-02 | 7.21788E-03 | 5.238054E+00 | -3.939652E+01 | 1.57397E+02 | -3.788016E+02 | 5.449649E+02 |
| 6 | 5.218281 | 1.238885E-01 | 2.123151E-01 | 2.118245E+00 | -3.604762E+01 | 2.554594E+02 | -9.915429E+02 | 2.170155E+03 |
| 8 | 2 | -1.410011E-01 | -1.202707E-01 | 2.105413E-01 | 2.920395E-01 | -1.063156E+00 | 1.262473E+00 | -7.720182E-01 |
| 9 | 0 | -1.139657E-01 | -2.873822E-02 | 1.01864E-01 | -5.750119E-02 | -2.023223E-02 | 3.089464E-02 | -9.243522E-03 |
| 10 | -50 | -1.817329E-02 | 1.398102E-01 | -2.096687E-01 | 1.820899E-01 | -1.079765E-01 | 4.300993E-02 | -1.075678E-02 |
| 11 | -50.626 | -8.207023E-02 | 1.09399E-01 | -6.967475E-02 | 2.457426E-02 | -5.512242E-03 | 8.417838E-04 | -8.932231E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 6.12637E-03 | -1.37507E-03 |
| 2 | 1.923617E-01 | -2.515384E-02 |
| 3 | 2.584982E+00 | -5.429041E-01 |
| 4 | 6.443952E+01 | -1.822291E+01 |
| 5 | -4.335976E+02 | 1.4728E+02 |
| 6 | -2.516943E+03 | 1.203568E+03 |
| 8 | 2.436273E-01 | -3.129373E-02 |
| 9 | 1.657277E-05 | 2.562846E-04 |
| 10 | 1.511579E-03 | -9.084631E-05 |
| 11 | 8.415414E-06 | -7.083819E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.16 | mm | 0.0246 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.2 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
