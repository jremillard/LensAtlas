# Miniature camera lens, 6 elements, 3.813 mm, f/2.05

- lens: US9383546B2/example-10
- source: US9383546B2
- example: Example 10, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.813
- f_number: 2.05
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.813 mm at f/2.05, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.027 | air | stop |
| 2 | 1.7839 | 0.553 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -16.92406 | 0.032 | air | asphere |
| 4 | 6.61382 | 0.275 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 2.41547 | 0.47 | air | asphere |
| 6 | 3062.69038 | 0.422 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 129.51927 | 0.286 | air | asphere |
| 8 | -5.58693 | 0.451 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.11033 | 0.095 | air | asphere |
| 10 | -1.7317 | 0.278 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -1.88742 | 0.291 | air | asphere |
| 12 | -21.92581 | 0.304 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.33553 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.564 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.8999668 | -1.34245E-01 | 5.1145611E-01 | -1.2431241E+00 | -4.3631124E-01 | 8.3364453E+00 | -1.9448364E+01 | 1.9612277E+01 |
| 3 | 29.883089 | -2.348695E-01 | -2.6614742E-01 | -1.0501039E+00 | 2.0383121E+01 | -6.2531832E+01 | 6.946471E+01 | 9.3589425E+00 |
| 4 | -907.707 | -4.7404444E-02 | 2.262816E-02 | -9.0606741E-01 | 5.1142671E+00 | -8.8640353E+00 | 6.2668031E+00 | -3.5724409E+00 |
| 5 | -10.9943436 | -5.9555981E-02 | 2.2873343E-01 | -2.9086897E-02 | -2.6355392E-01 | 3.6858155E-01 | -3.7324172E-01 | 1.3859989E-01 |
| 6 | 2626.5312 | -3.0383638E-01 | 7.2981483E-01 | -1.2935405E+00 | 7.8719056E-01 | 2.9092434E-01 | 7.2005808E-01 | -2.9884552E+00 |
| 7 | 5.0388639 | -3.0350281E-01 | 4.1680668E-01 | -2.4283454E-01 | -6.5345002E-01 | 7.2645216E-01 | 1.0224189E+00 | -1.9433241E+00 |
| 8 | -633.84183 | -6.4033538E-01 | 8.6223816E-01 | 2.0009737E-01 | -1.5017668E+00 | 6.3622332E-01 | 7.1958104E-01 | -8.8368426E-02 |
| 9 | -0.74462765 | -5.7700539E-01 | 2.1744465E+00 | -1.0948135E+00 | -7.5363966E+00 | 1.6247468E+01 | -7.7047529E+00 | -1.0414221E+01 |
| 10 | -3.9624709 | -2.7792323E-01 | 3.4222534E-01 | 2.0191706E-01 | -3.1081529E-01 | -2.9275846E-02 | 8.2565642E-02 | 3.067153E-02 |
| 11 | -1.14499304 | 4.3011341E-02 | -1.2069363E-01 | 1.5415399E-01 | 5.4900981E-02 | -1.1699685E-01 | 2.1233697E-02 | 9.555577E-03 |
| 12 | 74.959719 | -1.9604761E-01 | 4.5015247E-02 | 7.7474799E-02 | -7.6606738E-03 | -1.7832837E-02 | 5.1556538E-04 | 2.1415578E-03 |
| 13 | -5.3909603 | -2.4439879E-01 | 2.3973631E-01 | -1.0251788E-01 | 2.473776E-02 | -1.2162426E-02 | 9.4360281E-03 | -4.396857E-03 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 2.2569585E+00 | -2.8144261E+01 | 1.6653184E+01 | 2.4125912E+01 | -3.4647414E+01 | 1.2353203E+01 |
| 3 | -9.0191901E+01 | 8.1653303E+01 | -5.5735486E+01 | 6.9964202E+01 | -5.9135758E+01 | 1.8215971E+01 |
| 4 | -8.1717896E-01 | 1.2347336E+01 | -3.5823216E+00 | -2.7197245E+01 | 3.1583788E+01 | -1.0338203E+01 |
| 5 | 4.7432088E-01 | -5.9776069E-01 | -2.7252612E-01 | 9.9184608E-01 | -7.2180523E-01 | 1.8051754E-01 |
| 6 | 2.1749402E+00 | -1.7581871E-01 | 1.7443407E+00 | -3.7854482E+00 | 2.5355717E+00 | -5.7627895E-01 |
| 7 | -2.895546E-01 | 1.9238039E+00 | -4.5813046E-01 | -8.9312518E-01 | 5.8042039E-01 | -9.7743308E-02 |
| 8 | -6.9177968E-01 | 1.0528134E-01 | 2.990261E-01 | -5.7532725E-02 | -6.5490016E-02 | 2.0368065E-02 |
| 9 | 1.0521581E+01 | 3.0862117E+00 | -5.5509631E+00 | -8.0505696E-01 | 2.4085826E+00 | -6.7214479E-01 |
| 10 | -3.7489503E-02 | 2.0718745E-03 | 4.4825407E-03 | -3.6898303E-04 | -4.0498012E-04 | 7.2049067E-05 |
| 11 | 1.2106173E-03 | -5.242475E-03 | 1.787717E-03 | 2.47344E-03 | -2.0172706E-03 | 3.9163773E-04 |
| 12 | 3.3251434E-04 | -3.2637399E-04 | 9.6779276E-06 | 1.643165E-05 | -2.7306762E-06 | 1.3248636E-07 |
| 13 | 1.4122468E-03 | -4.6331105E-04 | 1.6179405E-04 | -4.1185184E-05 | 5.8520641E-06 | -3.4294203E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.813 | mm | 0.0153 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.102 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
