# Miniature camera lens, 6 elements, 3.545 mm, f/2.3

- lens: US11221465B2/embodiment-2
- source: US11221465B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.545
- f_number: 2.3
- half_field_deg: 42.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.545 mm at f/2.3, with a half field of
42.73 degrees.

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
- Half field: 42.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop in the patent, stop |
| 2 | 2.176 | 0.218 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.679 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.761 | 0.39 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 4.795 | 0.35 | air | 4 in the patent, asphere |
| 6 | -3.726 | 0.258 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -3.798 | 0.245 | air | 6 in the patent, asphere |
| 8 | -2.607 | 0.391 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.987 | 0.05 | air | 8 in the patent, asphere |
| 10 | -3.309 | 0.22 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -5.914 | 0.365 | air | 10 in the patent, asphere |
| 12 | 1.453 | 0.788 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.225 | 0.987 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.0166 | 3.6722E-03 | -2.9177E-02 | 3.1335E-01 | -1.027E+00 | -1.3403E+00 | 7.2914E+00 | -6.2927E+00 |
| 3 | 9.6073 | 3.8005E-01 | -8.2255E-01 | -1.809E-01 | 2.0845E+00 | -1.7877E+00 | 1.5519E+00 | -3.4485E+00 |
| 4 | 2.7802 | 3.3792E-01 | -8.7673E-01 | 2.5571E-01 | 1.722E+00 | -1.45E+00 | -1.2569E+00 | 9.071E-01 |
| 5 | 35.187 | -6.3283E-02 | -1.9324E-02 | 6.4273E-02 | -6.6761E-01 | -3.4E-01 | 6.9257E+00 | -7.8383E+00 |
| 6 | -0.66864 | -1.3834E-01 | -5.3295E-02 | 1.6094E-01 | 3.1372E-01 | -1.3167E+00 | 4.8662E+00 | -4.3069E+00 |
| 7 | 4.6814 | -2.8286E-02 | -9.368E-02 | 1.3233E-01 | 2.0191E-01 | -1.9485E-01 | 4.695E-01 | -3.824E-01 |
| 8 | -31.892 | -1.2383E-01 | 8.9766E-02 | -2.1791E-02 | -6.4757E-02 | 5.4578E-03 | 1.4357E-01 | -1.2436E-01 |
| 9 | 1.3964 | -5.5958E-02 | 8.8139E-02 | 8.1826E-03 | -5.9271E-03 | 2.3082E-03 | -9.4448E-05 | -2.3292E-03 |
| 10 | -26.13 | -3.9729E-02 | -1.3049E-02 | 2.4255E-03 | 9.3694E-04 | -2.4476E-03 | 1.2293E-03 | 5.0477E-04 |
| 11 | 1.124 | 1.7223E-02 | -2.1059E-02 | 7.327E-05 | 1.0576E-03 | 4.2506E-04 | 1.4546E-04 | -5.5281E-05 |
| 12 | -6.5076 | -8.3096E-02 | 1.1685E-02 | 1.6328E-04 | -4.2476E-05 | -5.0167E-06 | -1.8507E-06 | 2.7795E-07 |
| 13 | -3.9041 | -5.1272E-02 | 8.7324E-03 | -1.1414E-03 | 5.4892E-05 | 3.6856E-07 | -8.9546E-08 | 3.1506E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.545 | mm | 0.0142 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.73 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
