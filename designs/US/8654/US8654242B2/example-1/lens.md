# Miniature camera lens, 5 elements, 5.676 mm, f/2.8

- lens: US8654242B2/example-1
- source: US8654242B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.676
- f_number: 2.8
- half_field_deg: 31.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.676 mm at f/2.8, with a half field of 31.84 degrees.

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
- Half field: 31.835 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.198 | air | stop |
| 2 | 2.233 | 0.719 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -10.845 | 0.057 | air | asphere |
| 4 | 8.923 | 0.309 | 1.632 / 23.41 | element 2, asphere |
| 5 | 2.541 | 1.153 | air | asphere |
| 6 | -8.649 | 0.989 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.164 | 0.434 | air | asphere |
| 8 | -1.236 | 0.717 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.208 | 0.365 | air | asphere |
| 10 | -13.767 | 0.741 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 2.216 | 0.545 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.27712 | 1.0727E-03 | -9.7461E-04 | 4.9097E-03 | -3.5422E-03 | 1.7884E-05 | 9.0659E-04 | 0 |
| 3 | 30 | 2.8807E-02 | 4.4642E-03 | -2.4924E-02 | 3.666E-02 | -2.7454E-02 | 9.198E-03 | 0 |
| 4 | 9.1369 | -3.1674E-02 | 4.1982E-02 | -5.9335E-02 | 5.9406E-02 | -3.2711E-02 | 7.6099E-03 | 0 |
| 5 | -3.471 | -2.0407E-02 | 2.8638E-02 | 1.793E-03 | -2.9256E-02 | 3.9051E-02 | -2.1808E-02 | 4.4472E-03 |
| 6 | -30 | -2.9093E-02 | -2.0359E-02 | 2.0323E-02 | -1.7842E-02 | 6.3347E-03 | -7.779E-04 | 0 |
| 7 | -2.1956 | -2.689E-02 | 3.6781E-03 | -1.2738E-02 | 8.5083E-03 | -3.1449E-03 | 4.4186E-04 | 0 |
| 8 | -2.2049 | -1.956E-02 | 1.065E-02 | -4.7651E-04 | -9.6018E-04 | 1.6999E-04 | -7.3347E-06 | 0 |
| 9 | -3.1011 | -3.9066E-02 | 2.1035E-02 | -3.2228E-03 | 1.9546E-04 | -6.9519E-06 | 1.439E-06 | 0 |
| 10 | 10.018 | -3.2152E-02 | 2.7496E-03 | 3.7554E-04 | -8.9298E-05 | 1.285E-05 | -7.8443E-07 | 0 |
| 11 | -13.055 | -2.0428E-02 | 3.3677E-03 | -7.8814E-04 | 1.1238E-04 | -9.0963E-06 | 3.1728E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.676 | mm | 0.0227 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.282 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.835 deg | 3.658 | mm | 0.0732 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
