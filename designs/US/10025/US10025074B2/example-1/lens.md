# Miniature camera lens, 6 elements, 4.078 mm, f/2.04

- lens: US10025074B2/example-1
- source: US10025074B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.078
- f_number: 2.04
- half_field_deg: 42.27
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has
6 elements and 12 aspheric surfaces. The focal length is 4.078 mm at f/2.04, with a half field of
42.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.29 | air |  |
| 2 | infinity | -0.29 | air | stop |
| 3 | 1.7002 | 0.5985 | 1.543 / 56 | element 1, asphere |
| 4 | 10.9362 | 0.03 | air | asphere |
| 5 | 6.6683 | 0.217 | 1.65 / 21.5 | element 2, asphere |
| 6 | 3.1229 | 0.3583 | air | asphere |
| 7 | 26.875 | 0.4 | 1.543 / 56 | element 3, asphere |
| 8 | -101.0092 | 0.1477 | air | asphere |
| 9 | 9.8122 | 0.3053 | 1.635 / 23.9 | element 4, asphere |
| 10 | 5.4776 | 0.384 | air | asphere |
| 11 | 11.7603 | 0.9403 | 1.534 / 55.64 | element 5, asphere |
| 12 | -2.5797 | 0.2817 | air | asphere |
| 13 | 2.6841 | 0.5 | 1.534 / 55.64 | element 6, asphere |
| 14 | 1.0355 | 0.6553 | air | asphere |
| 15 | infinity | 0.11 | 1.514 / 51.4 |  |
| 16 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.1854 | 0 | -4.91905E-03 | 0 | 8.54321E-03 | 0 | -2.81149E-02 | 0 |
| 4 | 10 | 0 | -3.89198E-02 | 0 | 2.32519E-02 | 0 | 6.337E-03 | 0 |
| 5 | -10 | 0 | -3.24834E-02 | 0 | 5.5061E-02 | 0 | -2.59107E-02 | 0 |
| 6 | -20 | 0 | 7.5354E-02 | 0 | 9.7621E-02 | 0 | -6.3332E-01 | 0 |
| 7 | -10 | 0 | -2.22707E-02 | 0 | -4.55018E-02 | 0 | -1.4098E-03 | 0 |
| 8 | 10 | 0 | -7.0004E-02 | 0 | 2.8097E-03 | 0 | 4.80551E-02 | 0 |
| 9 | -10 | -1.30856E-02 | -1.28097E-01 | -2.15121E-01 | 3.23619E-01 | 5.26506E-02 | -1.43381E-01 | -7.6409E-02 |
| 10 | 6.9302 | 1.7015E-02 | -2.39961E-01 | 6.62364E-02 | 4.80865E-02 | 1.94121E-02 | -2.26108E-02 | -4.51467E-03 |
| 11 | -6.0808 | -2.60402E-02 | 6.87895E-02 | -1.21795E-01 | 2.18297E-02 | 2.8588E-02 | 3.49684E-03 | -1.1254E-02 |
| 12 | -10 | -7.81351E-02 | 2.87084E-02 | -8.38635E-03 | -2.3013E-02 | 1.19549E-02 | 1.07275E-02 | -1.83035E-03 |
| 13 | -0.53270629 | -7.22126E-02 | -3.68533E-01 | 1.59454E-01 | 3.54963E-02 | -5.21882E-03 | -1.14167E-02 | 4.77335E-04 |
| 14 | -4.470897391 | 2.84679E-03 | -1.87579E-01 | 1.03387E-01 | 2.74824E-02 | -3.82901E-02 | 8.43315E-03 | 2.00284E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.50152E-02 | 0 | 2.10166E-03 | 0 | -9.9283E-03 | 0 | 0 |
| 4 | -3.1147E-02 | 0 | 1.21655E-02 | 0 | -5.9624E-03 | 0 | 0 |
| 5 | 9.04787E-02 | 0 | -1.41545E-01 | 0 | 1.01735E-01 | 0 | -2.90403E-02 |
| 6 | 1.86224E+00 | 0 | -2.73398E+00 | 0 | 2.05419E+00 | 0 | -6.13763E-01 |
| 7 | 4.49516E-02 | 0 | -1.11968E-01 | 0 | 7.88884E-02 | 0 | -5.66499E-03 |
| 8 | -1.41403E-01 | 0 | 7.52715E-02 | 0 | 9.70642E-03 | 0 | -1.00559E-02 |
| 9 | 1.57153E-02 | 4.5926E-02 | 8.37891E-03 | 1.61446E-03 | -2.9421E-04 | -1.55504E-02 | -8.48047E-03 |
| 10 | -1.0624E-02 | 2.22176E-03 | 4.89549E-04 | 1.26199E-03 | 4.22124E-03 | 1.49329E-03 | -4.31687E-04 |
| 11 | -2.49101E-03 | 2.99706E-03 | -2.27216E-03 | 1.63351E-03 | -1.18608E-03 | 6.27788E-04 | 2.61491E-04 |
| 12 | -2.61353E-03 | -4.74795E-04 | -6.27555E-05 | 3.40627E-04 | 7.47762E-05 | -5.6715E-05 | -4.23616E-06 |
| 13 | 1.29271E-03 | 2.43223E-05 | -1.10982E-04 | 1.66015E-06 | 5.46284E-06 | -6.55294E-07 | 1.17427E-08 |
| 14 | 2.21149E-04 | 4.97873E-05 | -1.19196E-04 | -2.78027E-06 | 1.23514E-05 | -3.48218E-07 | -3.77253E-07 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 8.72838E-03 | 1.11889E-02 | 5.79253E-03 | -1.02873E-02 |
| 10 | -1.19841E-03 | -8.92957E-04 | -4.14969E-05 | 3.79747E-04 |
| 11 | -5.57477E-05 | -1.59742E-04 | -1.85844E-05 | 3.6391E-05 |
| 12 | 7.93983E-07 | 7.76129E-07 | -1.01528E-07 | 7.03531E-09 |
| 13 | 1.09989E-09 | -1.27282E-09 | -1.78785E-10 | 8.82465E-11 |
| 14 | -4.16696E-09 | 4.33598E-11 | 3.94055E-10 | 2.25099E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.078 | mm | 0.0163 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -9.254 | mm | 0.074 | printed | lens table of Example 1 in text.md |
| f_element4 | focal length of element 4 in air |  | -20.078 | mm | 0.161 | printed | lens table of Example 1 in text.md |
| f_element6 | focal length of element 6 in air |  | -3.529 | mm | 0.0282 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks surface 2 as
  the stop (STO).
