# Miniature camera lens, 5 elements, 3.809 mm, f/2.52

- lens: US9494773B2/embodiment-5
- source: US9494773B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.809
- f_number: 2.52
- half_field_deg: 35.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.809 mm at f/2.52, with a half field of 35.83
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
- Half field: 35.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 1.76 | 0.788 | 1.5251 / 56.27 | element 1, asphere |
| 3 | -11.342 | 0.025 | air | asphere |
| 4 | 5.761 | 0.3 | 1.6319 / 23.42 | element 2, asphere |
| 5 | 2.232 | 0.374 | air | asphere |
| 6 | -10.505 | 0.533 | 1.5251 / 56.27 | element 3, asphere |
| 7 | -2.504 | 0.106 | air | asphere |
| 8 | -1.473 | 0.383 | 1.5251 / 56.27 | element 4, asphere |
| 9 | -1.664 | 0.282 | air | asphere |
| 10 | 2.861 | 0.892 | 1.5251 / 56.27 | element 5, asphere |
| 11 | 1.341 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.516 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.917 | 2.696E-02 | 2.79E-02 | -4.667E-02 | -4.163E-02 | 6.953E-02 | 0 | 0 |
| 3 | 89.85 | 7.364E-02 | -2.672E-01 | 2.408E-01 | -8.438E-02 | 2.854E-02 | 0 | 0 |
| 4 | 0 | 1.87E-02 | -5.45E-02 | -1.626E-01 | 2.888E-01 | -8.292E-02 | 0 | 0 |
| 5 | 1.271 | -6.518E-02 | 2.086E-01 | -3.682E-01 | 3.351E-01 | -9.85E-02 | 0 | 0 |
| 6 | 76.82 | -1.238E-01 | -1.338E-02 | 1.788E-01 | -7.091E-02 | -3.139E-02 | 3.007E-02 | 0 |
| 7 | 0 | -5.451E-02 | -6.699E-02 | 1.128E-01 | -3.368E-02 | 2.421E-03 | 1.885E-03 | 0 |
| 8 | -5.419 | 8.161E-02 | -2.447E-02 | -7.46E-02 | 7.67E-02 | -2.239E-02 | -9.529E-04 | 0 |
| 9 | -6.814 | -5.883E-02 | 1.519E-01 | -1.655E-01 | 8.726E-02 | -1.865E-02 | 7.439E-04 | 0 |
| 10 | 0 | -2.531E-01 | 6.637E-02 | -4.082E-03 | 1.532E-04 | -5.775E-05 | -1.313E-05 | 0 |
| 11 | -2.845 | -1.395E-01 | 6.53E-02 | -2.218E-02 | 4.781E-03 | -5.903E-04 | 3.336E-05 | -3.589E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.809 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.83 deg | 2.791 | mm | 0.0558 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
