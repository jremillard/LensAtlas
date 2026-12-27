# Miniature camera lens, 5 elements, 5.85 mm, f/2.4

- lens: US12124005B2/example-4
- source: US12124005B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.85
- f_number: 2.4
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 8 aspheric surfaces. The focal length is 5.85 mm at f/2.4, with a half field of 23.3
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
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6646 | air | stop |
| 2 | 1.3922 | 0.8516 | 1.544 / 56.44 | element 1, asphere |
| 3 | 7.614 | 0.0774 | air | asphere |
| 4 | 4.6447 | 0.22 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.8646 | 0.5378 | air | asphere |
| 6 | 5.7092 | 0.2928 | 1.535 / 55.69 | element 3, asphere |
| 7 | 8.0859 | 1.5162 | air | asphere |
| 8 | -2.8923 | 0.2634 | 1.544 / 56.44 | element 4 |
| 9 | 6.7289 | 0.0466 | air |  |
| 10 | 27.5724 | 0.625 | 1.671 / 19.24 | element 5, asphere |
| 11 | -6.9411 | 0.2413 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3692 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3545181 | -2.702702E-03 | 1.690658E-01 | -6.992227E-01 | 1.838206E+00 | -2.975683E+00 | 3.001757E+00 | -1.824569E+00 |
| 3 | 50.13256 | 2.389806E-02 | 5.042862E-01 | -3.396021E+00 | 1.109747E+01 | -2.185762E+01 | 2.729899E+01 | -2.116428E+01 |
| 4 | 9.899036 | 6.1836E-02 | 2.314175E-01 | -2.301926E+00 | 8.21612E+00 | -1.627284E+01 | 1.979996E+01 | -1.458856E+01 |
| 5 | 1.031819 | 3.337282E-02 | 7.944843E-01 | -8.033979E+00 | 4.596008E+01 | -1.571177E+02 | 3.338735E+02 | -4.27866E+02 |
| 6 | 15.47422 | 1.080918E-01 | -4.264029E-01 | 2.687766E+00 | -8.439101E+00 | 1.386644E+01 | -8.028662E+00 | -7.412157E+00 |
| 7 | 35.29056 | 1.134836E-01 | -2.493675E-01 | 2.13209E+00 | -1.000032E+01 | 3.110313E+01 | -6.260202E+01 | 7.755663E+01 |
| 10 | -2.191734 | -1.861503E-01 | 4.9859E-01 | -8.42114E-01 | 6.26176E-01 | 2.574415E-03 | -3.280777E-01 | 2.234603E-01 |
| 11 | 10.5 | -3.699679E-01 | 8.172515E-01 | -1.162316E+00 | 1.010334E+00 | -5.572082E-01 | 1.950286E-01 | -4.185344E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 6.099332E-01 | -8.527277E-02 |
| 3 | 9.30589E+00 | -1.783652E+00 |
| 4 | 5.872986E+00 | -9.752703E-01 |
| 5 | 3.015266E+02 | -8.920394E+01 |
| 6 | 1.30677E+01 | -5.329113E+00 |
| 7 | -5.312373E+01 | 1.531615E+01 |
| 10 | -6.289596E-02 | 6.659814E-03 |
| 11 | 4.995873E-03 | -2.515902E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.85 | mm | 0.0234 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
