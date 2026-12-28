# Wide-angle lens, 6 elements, 1.5 mm, f/2.44

- lens: US11822058B2/example-3
- source: US11822058B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- f_number: 2.44
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.5 mm at f/2.44, with a half field of 75
degrees.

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
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.7782 | 0.2573 | 1.544 / 55.93 | element 1, asphere |
| 2 | 0.8571 | 0.4753 | air | asphere |
| 3 | 5.3716 | 0.2934 | 1.671 / 19.24 | element 2, asphere |
| 4 | 8.8138 | 0.0397 | air | asphere |
| 5 | infinity | -0.0179 | air | stop |
| 6 | 6.3437 | 0.366 | 1.535 / 55.69 | element 3, asphere |
| 7 | -1.2829 | 0.02 | air | asphere |
| 8 | 1.6142 | 0.5538 | 1.544 / 55.93 | element 4, asphere |
| 9 | -1.5129 | 0.1491 | air | asphere |
| 10 | -1.3033 | 0.296 | 1.661 / 20.37 | element 5, asphere |
| 11 | -55.1172 | 0.2602 | air | asphere |
| 12 | 1.8403 | 0.591 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.8187 | 0.2 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5736 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.100101E-02 | -7.175472E-02 | 5.041496E-02 | -1.211133E-02 | -5.047186E-03 | 3.045537E-03 | -1.927037E-04 |
| 2 | 0 | 5.148214E-02 | 1.559189E+00 | -6.871485E+00 | 1.093987E+01 | 1.814667E+01 | -5.477241E+01 | 5.664552E+00 |
| 3 | 0 | -6.631478E-01 | -1.850658E+00 | 5.899515E+00 | -1.267524E+01 | -1.460447E+01 | 7.666611E+01 | -2.42575E+01 |
| 4 | 0 | -4.955781E-01 | -1.304814E-01 | 6.626358E-01 | 9.497125E+00 | -5.985966E+01 | 6.866293E+01 | 7.676789E+01 |
| 6 | 0 | 2.860711E-01 | 1.136973E+00 | -7.961507E-01 | -3.273786E+00 | 6.748977E+00 | -3.731544E+00 | 2.955817E+00 |
| 7 | 0 | 2.045092E-01 | 1.015554E-02 | 2.769422E+00 | -2.566913E+00 | 1.101432E+00 | -1.108949E+00 | 1.264768E+00 |
| 8 | 0 | -3.426587E-02 | 7.480559E-01 | -7.950893E+00 | 4.650742E+01 | -1.385378E+02 | 2.063263E+02 | -1.250297E+02 |
| 9 | 0 | 1.011078E-02 | -4.296558E-01 | 2.376958E+00 | -9.460228E-01 | -9.733178E+00 | 2.177632E+01 | -1.55535E+01 |
| 10 | 0 | 2.806826E-01 | 3.891458E-01 | -8.228757E+00 | 4.115442E+01 | -1.043808E+02 | 1.265045E+02 | -5.756945E+01 |
| 11 | 0 | 3.101621E-01 | 4.042008E-01 | -2.019873E+00 | 5.090251E+00 | -9.063464E+00 | 8.956265E+00 | -3.548119E+00 |
| 12 | 0 | -4.938943E-01 | 9.032333E-01 | -1.803445E+00 | 2.562828E+00 | -2.191142E+00 | 9.866332E-01 | -1.784622E-01 |
| 13 | 0 | -3.455138E-01 | 3.223566E-01 | -3.193474E-01 | 1.923516E-01 | -5.751701E-02 | 2.854825E-03 | 1.31652E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.0 deg | 1.81 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
