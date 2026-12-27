# Miniature camera lens, 5 elements, 4.23 mm

- lens: US9557528B2/example-1
- source: US9557528B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta, Inc. from the patent "Image pickup lens and image pickup
device". It has 5 elements and 11 aspheric surfaces. The focal length is 4.23 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop, asphere |
| 2 | 1.884 | 0.51 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -45.319 | 0.06 | air | asphere |
| 4 | 8.277 | 0.23 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 2.311 | 0.41 | air | asphere |
| 6 | 7.49 | 0.56 | 1.5447 / 56.2 | element 3, asphere |
| 7 | infinity | 0.48 | air | asphere |
| 8 | -15.081 | 0.48 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -2.721 | 1.12 | air | asphere |
| 10 | -2.998 | 0.54 | 1.5305 / 55.7 | element 5, asphere |
| 11 | 11.833 | 0.62 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.99E+00 | 2.22E+00 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.020272 | 0 | 2.1761E-03 | 1.9366E-02 | -4.1471E-02 | 9.8748E-03 | 7.1809E-02 | -6.5602E-02 |
| 3 | 30 | 0 | 3.1067E-02 | -2.1519E-02 | 7.895E-03 | 1.0978E-03 | -3.8078E-02 | 4.2116E-02 |
| 4 | -11.802 | 0 | -2.1046E-02 | 4.778E-02 | -7.2465E-02 | 7.1978E-03 | 6.5257E-02 | -3.5582E-02 |
| 5 | -10.927 | 0 | 6.7528E-02 | 6.2994E-03 | -2.4145E-02 | 1.668E-02 | 8.4368E-03 | -6.2737E-03 |
| 6 | 22.585 | 0 | -3.4345E-02 | 4.3294E-03 | 1.7186E-02 | -1.1446E-02 | 5.238E-03 | -1.0561E-03 |
| 7 | 0 | 0 | -4.3789E-02 | 6.6696E-03 | -4.4142E-03 | 2.8354E-03 | 1.2391E-03 | -1.2019E-04 |
| 8 | -25.247 | 0 | -2.2966E-02 | 1.0703E-02 | -6.4318E-03 | -1.3726E-04 | 6.7066E-04 | -1.0982E-04 |
| 9 | -6.2257 | 0 | -1.9084E-02 | 1.978E-02 | -3.0251E-03 | -2.0296E-04 | 5.4352E-05 | -3.0457E-06 |
| 10 | -2.1964 | 0 | -1.784E-02 | 4.3295E-03 | 3.9813E-07 | -3.298E-05 | 5.7871E-07 | 7.7501E-08 |
| 11 | 3.7078 | 0 | -2.7884E-02 | 3.6214E-03 | -5.0977E-04 | 3.9976E-05 | -1.288E-06 | 2.1403E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.655908). The
  patent means something else, or the number was misread.
