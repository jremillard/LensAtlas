# Wide-angle lens, 6 elements, 1.05 mm, f/2

- lens: US10302918B2/example-1
- source: US10302918B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.05
- f_number: 2
- half_field_deg: 101
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has 6
elements and 10 aspheric surfaces. The focal length is 1.05 mm at f/2, with a half field of 101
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
- Half field: 101 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.6 | 1.3 | 1.58913 / 61.25 | element 1 |
| 2 | 3.728 | 1.573 | air |  |
| 3 | 6.998 | 0.565 | 1.54442 / 56 | element 2, asphere |
| 4 | 1.009 | 1.542 | air | asphere |
| 5 | 22.268 | 1.9 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.454 | 0.09 | air | asphere |
| 7 | infinity | 0.65 | air | stop |
| 8 | 3.319 | 1.253 | 1.54442 / 56 | element 4, asphere |
| 9 | -1.355 | 0.04 | air | asphere |
| 10 | -1.706 | 0.48 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.47 | 0.04 | air | asphere |
| 12 | 1.889 | 1.469 | 1.54442 / 56 | element 6, asphere |
| 13 | -2.54 | 0.172 | air | asphere |
| 14 | infinity | 1 | 1.517 / 64.2 |  |
| 15 | infinity | 1.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 4.3154 | 1.1015E-02 | -4.677E-03 | 5.046E-04 | -2.6017E-05 | 0 | 0 | 0 |
| 4 | -1.0548 | 1.1462E-01 | 3.2649E-02 | -2.506E-03 | -1.9729E-03 | 6.5523E-03 | -4.4618E-03 | 0 |
| 5 | 1.0357 | -9.0839E-03 | 1.4807E-02 | -1.9892E-02 | 8.8515E-03 | -1.537E-03 | -6.1087E-04 | 0 |
| 6 | -0.42476 | -1.2958E-02 | -1.8807E-02 | 6.6874E-02 | -1.2507E-01 | 1.2949E-01 | -7.0636E-02 | 1.5776E-02 |
| 8 | -3.9816 | -5.6676E-03 | -2.3305E-02 | 2.4803E-02 | -4.5051E-02 | 3.1194E-02 | -1.119E-02 | 0 |
| 9 | -0.57721 | 1.2233E-02 | 5.4986E-03 | 4.3862E-03 | -2.6441E-02 | 2.8888E-02 | -1.0875E-02 | 0 |
| 10 | -1.4118 | 1.4062E-02 | -6.0693E-02 | 3.6215E-02 | -1.4884E-03 | -7.7638E-04 | 0 | 0 |
| 11 | -0.99106 | 4.1967E-03 | -3.7657E-02 | 3.3146E-02 | -1.3882E-02 | 2.3377E-03 | 0 | 0 |
| 12 | -5 | -1.6943E-02 | 3.8994E-03 | 2.1169E-03 | -1.0773E-03 | 1.4682E-04 | 0 | 0 |
| 13 | -0.37308 | -2.7541E-02 | 9.288E-03 | -2.9392E-03 | 7.2335E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.05 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
