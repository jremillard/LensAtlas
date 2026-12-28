# Miniature camera lens, 5 elements, 3.4 mm, f/2.23

- lens: US9195031B2/example-7
- source: US9195031B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.23
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.4 mm at f/2.23, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.164 | air | stop |
| 2 | 1.566 | 0.482 | 1.544 / 55.57 | element 1, asphere |
| 3 | 89.64 | 0.061 | air | asphere |
| 4 | 13.658 | 0.228 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.183 | 0.231 | air | asphere |
| 6 | 2.358 | 0.309 | 1.544 / 55.57 | element 3, asphere |
| 7 | 3.998 | 0.463 | air | asphere |
| 8 | -3.026 | 0.577 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.834 | 0.228 | air | asphere |
| 10 | -18.473 | 0.376 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.009 | 0.25 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.767 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.2473 | -1.623E-02 | -5.495E-02 | 2.305E-02 | -1.171E-01 | 3.174E-01 | -4.319E-01 |
| 3 | 0 | -2.286E-01 | 1.042E+00 | -2.956E+00 | 4.726E+00 | -4.759E+00 | 2.069E+00 |
| 4 | 0 | -3.276E-01 | 1.669E+00 | -4.227E+00 | 6.548E+00 | -6.6E+00 | 3.101E+00 |
| 5 | -9.169 | -1.177E-01 | 8.082E-01 | -1.409E+00 | 1.594E+00 | -1.433E+00 | 6.806E-01 |
| 6 | 0 | -2.18E-01 | 1.315E-01 | -9.956E-02 | 1.815E-01 | -1.033E-01 | 0 |
| 7 | 0 | -8.966E-02 | -1.463E-02 | -5.97E-02 | 7.27E-02 | 0 | 0 |
| 8 | 0 | -1.524E-02 | 6.179E-02 | -2.572E-02 | -4.389E-02 | 1.874E-02 | 0 |
| 9 | -3.438 | -1.375E-01 | 1.21E-01 | -3.094E-02 | 2.475E-02 | -1.596E-02 | 2.703E-03 |
| 10 | 0 | -1.172E-01 | 3.168E-02 | 5.896E-03 | -3.653E-03 | 5.494E-04 | -2.701E-05 |
| 11 | -7.124 | -1.095E-01 | 4.7E-02 | -1.609E-02 | 3.512E-03 | -4.539E-04 | 2.607E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.16 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.9 deg | 2.86 | mm | 0.0572 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
