# Miniature camera lens, 5 elements, 3.49 mm, f/2

- lens: US8947790B2/embodiment-6
- source: US8947790B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.49
- f_number: 2
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.49 mm at f/2, with a half field of
40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.295 | air | stop |
| 2 | 1.462 | 0.42 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.554 | 0.082 | air | asphere |
| 4 | 1.936 | 0.254 | 1.543 / 56.5 | element 2, asphere |
| 5 | 2.127 | 0.41 | air | asphere |
| 6 | -14.286 | 0.411 | 1.535 / 56.3 | element 3, asphere |
| 7 | -5.192 | 0.45 | air | asphere |
| 8 | -15.278 | 0.449 | 1.65 / 21.4 | element 4, asphere |
| 9 | 22.835 | 0.07 | air | asphere |
| 10 | 1.533 | 0.868 | 1.514 / 56.8 | element 5, asphere |
| 11 | 1.327 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0016272 | -1.7031E-02 | 1.0273E-01 | -2.1969E-01 | 3.1823E-01 | -2.1195E-01 | 4.5107E-02 | 2.0314E-02 |
| 3 | -21.451 | -5.9872E-02 | -1.2638E-01 | 7.2192E-01 | -1.3816E+00 | 1.2932E+00 | -4.3628E-01 | -5.6936E-02 |
| 4 | -3.7302 | -2.6799E-01 | -2.8494E-02 | 6.664E-01 | -1.1377E+00 | 1.0077E+00 | -3.9086E-01 | -4.6945E-02 |
| 5 | -2.2728 | -8.0444E-02 | -7.142E-02 | 3.0023E-01 | -5.1386E-02 | -2.2216E-01 | 2.2374E-01 | -3.798E-02 |
| 6 | -30 | -9.4773E-02 | -1.531E-01 | -2.4352E-01 | 2.1183E+00 | -5.0178E+00 | 5.2532E+00 | -1.9518E+00 |
| 7 | -30 | -8.215E-02 | -1.1057E-01 | -5.4047E-01 | 1.9159E+00 | -2.6657E+00 | 1.7428E+00 | -4.1188E-01 |
| 8 | 5 | 3.0409E-01 | -5.827E-01 | 5.3778E-01 | -3.8275E-01 | 1.5884E-01 | -3.122E-02 | 2.2208E-03 |
| 9 | 5 | 1.2139E-01 | -1.6977E-01 | 9.189E-02 | -3.8529E-02 | 1.2161E-02 | -2.1565E-03 | 1.5115E-04 |
| 10 | -2.0711 | -3.4326E-01 | 2.0245E-01 | -7.1891E-02 | 1.671E-02 | -2.4323E-03 | 1.9959E-04 | -7.0295E-06 |
| 11 | -3.1575 | -1.567E-01 | 8.7422E-02 | -3.8677E-02 | 1.1309E-02 | -1.9616E-03 | 1.7963E-04 | -6.6401E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.49 | mm | 0.014 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.54 | mm | 0.0443 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 26.97 | mm | 0.216 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.02 | mm | 0.12 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.02 | mm | 0.112 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 44.87 | mm | 0.359 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
