# Miniature camera lens, 5 elements, 3.71 mm, f/2

- lens: US12222581B2/example-3
- source: US12222581B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.71 mm at f/2, with a half field of 39.2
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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.2567 | 0.6029 | 1.535 / 55.69 | element 1, asphere |
| 3 | 6.5407 | 0.055 | air | asphere |
| 4 | 8.5569 | 0.2 | 1.661 / 20.37 | element 2, asphere |
| 5 | 2.9202 | 0.3516 | air | asphere |
| 6 | -29.7105 | 0.35 | 1.614 / 25.59 | element 3, asphere |
| 7 | -22.9016 | 0.4323 | air | asphere |
| 8 | -8.2205 | 0.4827 | 1.535 / 55.69 | element 4, asphere |
| 9 | -1.4407 | 0.2437 | air | asphere |
| 10 | -7.4351 | 0.4901 | 1.535 / 55.69 | element 5, asphere |
| 11 | 1.4587 | 0.2 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.5725 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6668214 | 1.989012E-02 | 1.978578E-01 | -7.201051E-01 | 1.604464E+00 | -2.031517E+00 | 1.390359E+00 | -4.460032E-01 |
| 3 | -5.114133 | -4.179678E-02 | -1.140865E+00 | 6.466479E+00 | -1.686523E+01 | 2.38986E+01 | -1.796195E+01 | 5.594201E+00 |
| 4 | -14.89161 | -8.472497E-02 | -8.944283E-01 | 6.951172E+00 | -1.998679E+01 | 3.042297E+01 | -2.424807E+01 | 8.029214E+00 |
| 5 | 4.608653 | -1.169848E-02 | -3.047677E-01 | 3.96571E+00 | -1.34187E+01 | 2.426961E+01 | -2.271808E+01 | 9.133377E+00 |
| 6 | -34.88642 | -1.763371E-01 | -1.238215E-01 | 7.063517E-01 | -2.067942E+00 | 3.518877E+00 | -3.284861E+00 | 1.418944E+00 |
| 7 | -9.083439 | -1.602831E-01 | 1.399731E-01 | -6.647682E-01 | 1.653086E+00 | -2.212561E+00 | 1.573961E+00 | -4.364162E-01 |
| 8 | -90 | 3.818288E-02 | -2.430883E-01 | 1.451299E-01 | 2.316909E-01 | -5.846337E-01 | 5.271569E-01 | -2.345443E-01 |
| 9 | -5.584872 | -3.645676E-02 | -9.759621E-02 | 1.363715E-01 | -6.054163E-02 | 2.287392E-02 | -1.700597E-02 | 8.514921E-03 |
| 10 | 3.396063 | -2.857302E-01 | 9.306931E-02 | 1.064962E-01 | -9.939096E-02 | 3.743477E-02 | -7.643593E-03 | 8.597623E-04 |
| 11 | -8.683961 | -1.803096E-01 | 1.293231E-01 | -7.210428E-02 | 2.987608E-02 | -9.067645E-03 | 1.912119E-03 | -2.605355E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 5.14946E-02 | -4.465142E-03 |
| 9 | -1.968887E-03 | 1.696616E-04 |
| 10 | -4.71646E-05 | 8.158509E-07 |
| 11 | 2.03655E-05 | -6.854058E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.2 deg | 3.07 | mm | 0.0614 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
