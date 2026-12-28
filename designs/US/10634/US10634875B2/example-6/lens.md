# Miniature camera lens, 6 elements, 4.47 mm, f/1.84

- lens: US10634875B2/example-6
- source: US10634875B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.47
- f_number: 1.84
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SHARP KABUSHIKI KAISHA from the patent "Imaging lens". It has 6 elements
and 11 aspheric surfaces. The focal length is 4.47 mm at f/1.84, with a half field of 39.4 degrees.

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
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.331 | air | stop |
| 2 | 1.9671 | 0.829 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 6.7229 | 0.08 | air | asphere |
| 4 | -96.8452 | 0.231 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 5.6857 | 0.237 | air | asphere |
| 6 | 1.9658 | 0.34 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 3.566 | 0.763 | air | asphere |
| 8 | -5.5301 | 0.561 | 1.5443 / 55.86 | element 4, asphere |
| 9 | -2.2414 | 0.045 | air | asphere |
| 10 | 5.2755 | 0.638 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.8643 | 0.3993 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.6406 | air |  |
| 14 | -3.9589 | 0.395 | 1.5348 / 55.66 | element 6, asphere |
| 15 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6554083 | 2.910972E-03 | -1.975126E-03 | -2.223977E-03 | -2.242683E-03 | -7.87683E-04 | 0 | 0 |
| 3 | 0 | -1.190573E-01 | 9.450389E-02 | -8.241565E-02 | 3.997493E-02 | -8.619196E-03 | 0 | 0 |
| 4 | 0 | -2.09885E-01 | 4.492841E-01 | -4.861341E-01 | 3.23884E-01 | -1.170813E-01 | 1.773051E-02 | 0 |
| 5 | 0 | -2.123274E-01 | 4.865837E-01 | -5.140692E-01 | 3.293532E-01 | -1.128444E-01 | 1.567284E-02 | 0 |
| 6 | 0 | -1.630617E-01 | 1.721073E-01 | -2.654728E-01 | 3.005246E-01 | -2.247849E-01 | 9.434337E-02 | -1.575327E-02 |
| 7 | 0 | -2.381408E-02 | -1.311605E-02 | 1.123472E-02 | -4.103204E-02 | 5.738538E-02 | -3.568078E-02 | 9.130114E-03 |
| 8 | 3.492225 | 5.167925E-02 | -8.446293E-02 | 1.412327E-01 | -1.882096E-01 | 1.394353E-01 | -5.32469E-02 | 7.979448E-03 |
| 9 | -3.686693 | 8.351729E-02 | -1.083386E-01 | 5.349889E-02 | -2.278143E-03 | -6.80359E-03 | 2.257518E-03 | -2.303553E-04 |
| 10 | 0 | -2.037129E-02 | -1.06604E-01 | 7.414793E-02 | -2.329516E-02 | 4.016764E-03 | -3.664283E-04 | 1.336379E-05 |
| 11 | -2.719974 | -7.21208E-02 | 1.641875E-02 | -1.699682E-03 | -2.293455E-04 | 9.382161E-05 | -1.175975E-05 | 5.488067E-07 |
| 14 | 0 | 3.44421E-02 | -3.530545E-03 | 1.293996E-04 | 1.07806E-05 | -1.010446E-06 | 4.671891E-09 | 1.287345E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.47 | mm | 0.0179 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.4 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
