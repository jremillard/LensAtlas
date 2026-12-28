# Wide-angle lens, 5 elements, 3.608 mm, f/1.9

- lens: US10162154B2/embodiment-5
- source: US10162154B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.608
- f_number: 1.9
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.608 mm at
f/1.9, with a half field of 47.5 degrees.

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
- Half field: 47.5001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 2.189665719 | 0.477 | 1.515 / 56.55 | element 1, asphere |
| 3 | 8.918315222 | 0 | air | asphere |
| 4 | infinity | 0.246 | air |  |
| 5 | 7.003056074 | 0.2 | 1.642 / 22.46 | element 2, asphere |
| 6 | 2.920851274 | 0.138 | air | asphere |
| 7 | 4.653985604 | 0.362 | 1.545 / 55.96 | element 3, asphere |
| 8 | 98.53659565 | 0.552 | air | asphere |
| 9 | -2.838031344 | 0.574 | 1.545 / 55.96 | element 4, asphere |
| 10 | -0.908515551 | 0.101 | air | asphere |
| 11 | 2.741923742 | 0.5 | 1.545 / 55.96 | element 5, asphere |
| 12 | 0.832282462 | 0.699 | air | asphere |
| 13 | infinity | 0.42 | 1.517 / 64.13 |  |
| 14 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.50716 | 8.913278E-02 | 2.168711E-02 | -5.284028E-01 | 1.385517E+00 | -2.021124E+00 | 1.545112E+00 | -5.04611E-01 |
| 3 | 52.33785 | -1.339765E-01 | 2.499367E-01 | -1.026952E+00 | 1.862987E+00 | -1.9595E+00 | 1.12289E+00 | -2.816156E-01 |
| 5 | -89.99769 | -1.830976E-01 | 1.887057E-01 | -7.193344E-01 | 1.223219E+00 | -1.030845E+00 | 4.595176E-01 | -9.021415E-02 |
| 6 | -41.6556 | -9.999981E-02 | 3.429158E-01 | -9.476619E-01 | 1.347754E+00 | -1.01941E+00 | 3.919304E-01 | -6.233154E-02 |
| 7 | -13.87658 | -2.55807E-01 | 6.421288E-01 | -1.009673E+00 | 9.80879E-01 | -6.022611E-01 | 2.265596E-01 | -3.940238E-02 |
| 8 | -90 | -2.214762E-01 | 3.794872E-01 | -6.740963E-01 | 9.184728E-01 | -8.126355E-01 | 3.962298E-01 | -7.666665E-02 |
| 9 | 1.755347 | -1.850487E-01 | 2.301196E-01 | -3.839387E-01 | 4.833072E-01 | -3.371262E-01 | 1.256189E-01 | -1.960607E-02 |
| 10 | -2.005226 | -3.81831E-02 | 1.97543E-02 | -8.668957E-02 | 9.047108E-02 | -2.511224E-02 | -7.460095E-04 | 7.758527E-04 |
| 11 | -89.99959 | 2.886319E-02 | -5.073381E-02 | 2.831889E-02 | -9.613444E-03 | 1.857748E-03 | -1.838385E-04 | 7.241752E-06 |
| 12 | -5.161434 | -3.911445E-02 | 9.902588E-03 | -2.225475E-03 | 2.934581E-04 | -2.732525E-05 | 1.900364E-06 | -7.543135E-08 |

| surface | A18 |
|---|---|
| 2 | 5.170214E-05 |
| 3 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6076 | mm | 0.0144 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.489 | mm | 0.0439 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.889 | mm | 0.0631 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.93 | mm | 0.0714 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.214 | mm | 0.0177 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.411 | mm | 0.0193 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -7.95733): printed focal lengths are computed at the
  555 nm reference wavelength; the V=22.46 index is a d-line value.
