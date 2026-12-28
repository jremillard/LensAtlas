# Miniature camera lens, 4 elements, 3.88 mm, f/2.1

- lens: US9671587B2/example-5
- source: US9671587B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.1
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of five optical
elements". It has 4 elements and 10 aspheric surfaces. The focal length is 3.88 mm at f/2.1, with a
half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.312 | air | stop |
| 2 | 1.567 | 0.534 | 1.544 / 55.57 | element 1, asphere |
| 3 | -48.853 | 0.03 | air | asphere |
| 4 | 5.406 | 0.19 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.924 | 0.544 | air | asphere |
| 6 | infinity | 0.432 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.326 | air | asphere |
| 8 | -6.941 | 0.367 | 1.544 / 55.57 | element 3, asphere |
| 9 | -1.516 | 0.783 | air | asphere |
| 10 | -3.8 | 0.388 | 1.535 / 56.16 | element 4, asphere |
| 11 | 2.532 | 0.16 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.3238 | 1.303E-03 | -1.657E-02 | 1.191E-02 | -1.644E-02 | 1.95E-02 | -1.568E-02 |
| 3 | 0 | -7.482E-02 | 3.419E-01 | -6.905E-01 | 8.565E-01 | -6.098E-01 | 1.774E-01 |
| 4 | 0 | -2.154E-01 | 6.084E-01 | -1.009E+00 | 1.144E+00 | -7.857E-01 | 2.355E-01 |
| 5 | -2.783 | -9.312E-02 | 3.238E-01 | -3.404E-01 | 2.918E-01 | -1.589E-01 | 5.025E-02 |
| 6 | 0 | -1.565E-01 | 1.97E-02 | -5.748E-02 | 3.412E-02 | -2.733E-02 | 0 |
| 7 | 0 | -1.516E-01 | -3.383E-02 | -1.25E-02 | -1.59E-03 | 0 | 0 |
| 8 | 0 | 1.055E-02 | -3.004E-02 | -2.477E-02 | 9.263E-03 | 1.102E-03 | 0 |
| 9 | -4.28 | -2.766E-02 | 5.24E-02 | -2.761E-02 | 6.397E-03 | -1.386E-04 | 0 |
| 10 | 0 | -6.504E-02 | 1.142E-02 | 3.132E-03 | -7.375E-04 | 3.586E-05 | 0 |
| 11 | -11.23 | -6.758E-02 | 2.173E-02 | -6.288E-03 | 1.014E-03 | -8.117E-05 | 2.424E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.84 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.7 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
