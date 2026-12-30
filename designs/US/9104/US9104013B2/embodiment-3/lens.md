# Miniature camera lens, 5 elements, 3.455 mm, f/2.2

- lens: US9104013B2/embodiment-3
- source: US9104013B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.455
- f_number: 2.2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.455 mm at f/2.2, with a half field of 39
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7927 | 0.565 | 1.5441 / 56.12 | element 1, asphere |
| 2 | -20.5906 | 0.09 | air | asphere |
| 3 | 12.38887 | 0.36 | 1.6355 / 23.97 | element 2, asphere |
| 4 | 2.32164 | 0.265 | air | asphere |
| 5 | 7.94105 | 0.52 | 1.5441 / 56.12 | element 3, asphere |
| 6 | -9.92333 | 0.35 | air | asphere |
| 7 | -2.27433 | 0.55 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -0.76391 | 0.05 | air | asphere |
| 9 | 5.79388 | 0.475 | 1.5441 / 56.12 | element 5, asphere |
| 10 | 0.75913 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.5441 / 56.12 |  |
| 12 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.64201 | 8.4992E-03 | -9.2351E-03 | -5.0193E-02 | 2.0267E-02 | -4.7726E-03 | -1.5248E-01 | 1.153E-01 |
| 2 | 129.4 | -5.6253E-02 | -7.7557E-02 | 2.7533E-02 | -6.9768E-02 | 4.0778E-02 | 3.9567E-02 | -4.2979E-02 |
| 3 | -1148.6 | -5.1835E-02 | -8.7628E-02 | 1.1579E-01 | -6.5637E-02 | 7.5713E-02 | 1.1254E-02 | -3.6374E-02 |
| 4 | -1.4598 | -2.7484E-02 | 2.6883E-02 | 6.431E-02 | -7.9842E-02 | 7.2871E-02 | -5.6664E-03 | -2.05E-02 |
| 5 | -81.008 | -1.0521E-02 | -5.6174E-03 | 1.2263E-02 | 0 | 0 | 0 | 0 |
| 6 | 32.404 | -1.9524E-02 | 5.2429E-04 | -1.7717E-03 | 0 | 0 | 0 | 0 |
| 7 | 1.4927 | 3.1228E-02 | -5.204E-02 | 5.6521E-02 | -1.7393E-02 | 2.6175E-04 | -3.5432E-04 | 1.0389E-03 |
| 8 | -3.8468 | -1.2023E-01 | 4.8011E-02 | -1.4587E-02 | 1.125E-02 | -9.3358E-04 | 1.9753E-05 | -1.8652E-04 |
| 9 | 5.8046 | -1.2655E-01 | 2.4097E-02 | 3.6496E-04 | -4.7028E-04 | 1.3786E-05 | 1.445E-05 | -2.5152E-06 |
| 10 | -5.878 | -6.4569E-02 | 2.0197E-02 | -5.3573E-03 | 7.8795E-04 | -4.1192E-05 | -3.6781E-06 | 4.5121E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.455 | mm | 0.0138 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
