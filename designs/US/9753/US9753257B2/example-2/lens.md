# Miniature camera lens, 7 elements, 2.985 mm, f/2.48

- lens: US9753257B2/example-2
- source: US9753257B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.985
- f_number: 2.48
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 7 elements and 14 aspheric surfaces. The focal length is
2.985 mm at f/2.48, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.90613 | 0.256 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 5.56656 | 0.486 | air | asphere |
| 3 | 1.4215 | 0.471 | 1.54488 / 54.87 | element 2, asphere |
| 4 | 5.81957 | 0.2 | air | asphere |
| 5 | 2.87373 | 0.26 | 1.6335 / 23.62 | element 3, asphere |
| 6 | 1.71667 | 0.251 | air | asphere |
| 7 | infinity | 0.03 | air | stop |
| 8 | 5.34697 | 0.64 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.65126 | 0.289 | air | asphere |
| 10 | -2.19445 | 0.277 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -49.98205 | 0.133 | air | asphere |
| 12 | 3.33372 | 0.651 | 1.54488 / 54.87 | element 6, asphere |
| 13 | -1.10449 | 0.283 | air | asphere |
| 14 | -0.98834 | 0.289 | 1.54488 / 54.87 | element 7, asphere |
| 15 | 3.63991 | 0.3 | air | asphere |
| 16 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.7309634 | 6.9762682E-02 | -3.7308214E-02 | 4.3070001E-05 | 5.7189295E-03 | -5.2358188E-03 | 5.8374587E-03 | -2.6762189E-03 |
| 2 | 3.823482 | -3.419528E-02 | -2.0913096E-02 | 2.196475E-02 | 3.0598625E-03 | -7.8705935E-03 | 2.948921E-03 | -1.7600547E-03 |
| 3 | -5.4015081 | 1.1864563E-01 | -1.7014567E-02 | -1.19116E-01 | -1.8007609E-01 | 4.5638773E-01 | -2.942609E-01 | 2.9991872E-01 |
| 4 | 3.4712603 | 1.0489649E-01 | -6.4797581E-03 | -2.562363E-01 | 4.7221015E-01 | -2.8937893E-01 | -3.0239251E-01 | 5.8383918E-01 |
| 5 | 4.8458207 | -4.0126871E-03 | 2.3436873E-01 | -1.0415983E+00 | 1.4199489E+00 | -5.0207368E-01 | -4.4272148E-01 | -2.3844202E+00 |
| 6 | 4.278418 | -1.1248435E-01 | 3.1530293E-01 | -1.3112659E+00 | -1.6039866E+00 | 1.0051395E+01 | -5.7121505E-01 | -2.7502018E+01 |
| 8 | -17.383112 | -1.8412784E-02 | 3.5398369E-02 | 1.6122142E-01 | -2.8280062E+00 | 4.870776E+00 | 9.6349165E+00 | -3.0659926E+01 |
| 9 | 1.8966861 | -7.7658348E-02 | -2.1978859E-01 | 5.1629715E-01 | -6.7418226E-02 | -4.4172506E-01 | -2.6005817E+00 | 5.9929939E+00 |
| 10 | -0.24890172 | -2.018227E-01 | -3.8423876E-02 | 1.0202147E+00 | -3.3493241E+00 | 4.8048678E+00 | -4.7612783E-01 | -3.1381286E+00 |
| 11 | -2.8532279 | -4.6252314E-01 | 2.2572422E-01 | 1.0859537E+00 | -1.2181164E+00 | -2.7651757E-01 | -9.5962388E-01 | 3.4521934E+00 |
| 12 | -2.7035388 | -4.3865545E-01 | 3.7293041E-01 | 4.5514461E-01 | -7.2253774E-01 | 2.7922765E-02 | -4.5134818E-04 | 3.4999022E-01 |
| 13 | -4.1498362 | -3.4138178E-02 | 2.1008941E-02 | 1.5625394E-01 | 2.2922743E-04 | -1.5281911E-01 | 3.4977254E-02 | 3.761073E-03 |
| 14 | -4.2414251 | -7.7076752E-02 | 3.8599893E-03 | 6.1531735E-02 | 1.1495902E-01 | -4.2403227E-01 | 3.2561961E-01 | 5.8274056E-02 |
| 15 | -20.999994 | -9.2317044E-02 | 1.430865E-02 | 1.0556087E-01 | -2.904556E-01 | 3.6706001E-01 | -1.895031E-01 | -3.1397861E-02 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | -7.3704492E-04 | 9.6479993E-04 | -1.9591363E-04 | -9.0582926E-06 | -4.7705144E-06 | 2.721565E-06 |
| 2 | 1.6105906E-03 | -8.8518626E-04 | 4.3219972E-04 | -1.6624779E-04 | 2.727602E-05 | -1.4712007E-07 |
| 3 | -5.6916528E-01 | 3.324466E-01 | 1.5348739E-01 | -1.74255E-01 | 9.4006703E-03 | 1.443252E-02 |
| 4 | -8.5211502E-01 | 1.1708141E+00 | -6.6589926E-01 | 1.2580507E-02 | 5.366257E-02 | 7.5088561E-03 |
| 5 | 4.2955015E+00 | -2.2235265E-01 | -5.2088435E-01 | -2.2381378E+00 | 9.4967881E-01 | 3.7315094E-01 |
| 6 | -1.6642528E+01 | 9.8353924E+01 | -4.6109134E+01 | 1.7351169E+01 | -1.1567826E+02 | 8.3957043E+01 |
| 8 | 8.3360445E+00 | 1.7342024E+01 | 1.9269531E+01 | -4.4304322E+00 | -7.0216501E+01 | 4.9480376E+01 |
| 9 | -6.4028022E+00 | 8.6756726E+00 | -6.7335398E+00 | 6.4817108E-01 | -2.5536988E+00 | 3.2512013E+00 |
| 10 | -5.4981096E+00 | 1.0368184E+01 | -1.4834473E+00 | 4.1711325E+00 | -1.3024776E+01 | 6.7106559E+00 |
| 11 | -4.5087407E-01 | -3.7127929E+00 | 2.6851255E+00 | -3.6779451E-01 | -4.4577341E-02 | -3.6170306E-02 |
| 12 | -7.1599494E-02 | -1.3012963E-01 | -1.4744898E-01 | 2.9626949E-01 | -1.5699085E-01 | 2.8858911E-02 |
| 13 | 2.9117404E-02 | -1.9666046E-02 | 6.7692099E-03 | -2.1784809E-03 | -1.8448484E-03 | 1.1662477E-03 |
| 14 | -2.7395994E-02 | -1.1692062E-01 | 3.89518E-02 | 6.8860088E-03 | 9.3219884E-03 | -5.3136187E-03 |
| 15 | 7.7206638E-02 | -1.7656708E-02 | -1.7260004E-02 | 1.3603145E-02 | -4.0535179E-03 | 4.775217E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.985 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.893 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
