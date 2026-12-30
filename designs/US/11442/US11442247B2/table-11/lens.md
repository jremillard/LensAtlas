# Miniature camera lens, 6 elements, 2.55 mm, f/2.2

- lens: US11442247B2/table-11
- source: US11442247B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.55
- f_number: 2.2
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 11 aspheric surfaces. The focal length is 2.55 mm at f/2.2, with a half field of 15
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.000 | 0.277 | 1.5371 / 59.7 | element 1 |
| 2 | 3.048 | 0.47 | air | asphere |
| 3 | infinity | 0 | air |  |
| 4 | 7.066 | 0.542 | 1.5371 / 59.7 | element 2, asphere |
| 5 | -1.910 | 0.113 | air | asphere |
| 6 | -21.273 | 0.557 | 1.5371 / 59.7 | element 3, asphere |
| 7 | -1.514 | 0.028 | air | asphere |
| 8 | 5.988 | 0.249 | 1.6689 / 21.9 | element 4, asphere |
| 9 | 2.805 | 0.563 | air | asphere |
| 10 | 2.062 | 0.249 | 1.5371 / 59.7 | element 5, asphere |
| 11 | 1.953 | 0.302 | air | asphere |
| 12 | 36.355 | 0.249 | 1.6689 / 21.9 | element 6, asphere |
| 13 | 2.041 | 0.16 | air | asphere |
| 14 | infinity | 0.21 | 1.5187 / 64.0 | filter or cover glass |
| 15 | infinity | 0.452 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.06E-01 | 1.034E-01 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | -2.672E-02 | -2.048E-01 | 6.523E-02 | -6.922E-01 | 0 | 0 | 0 |
| 5 | 0 | -4.406E-02 | -6.568E-01 | 1.188E+00 | -1.012E+00 | 0 | 0 | 0 |
| 6 | 0 | -1.898E-01 | -5.761E-01 | 1.017E+00 | -3.654E-01 | 0 | 0 | 0 |
| 7 | 0 | -2.372E-01 | 2.461E-01 | -2.351E-01 | 1.655E-01 | 0 | 0 | 0 |
| 8 | 0 | 6.785E-02 | 5.892E-02 | -1.329E-01 | 4.258E-02 | 0 | 0 | 0 |
| 9 | 0 | 2.13E-01 | -1.065E-01 | -1.24E-01 | 1.684E-01 | -9.393E-02 | 2.759E-02 | -3.419E-03 |
| 10 | 0 | -2.697E-01 | 1.788E-01 | -2.73E-01 | 3.048E-01 | -1.842E-01 | 5.848E-02 | -7.848E-03 |
| 11 | 0 | -5.522E-02 | -1.344E-01 | 1.143E-01 | -3.301E-02 | -6.984E-03 | 5.112E-03 | -6.594E-04 |
| 12 | 0 | 3.781E-03 | -5.498E-02 | 6.225E-02 | -2.251E-02 | -2.898E-03 | 2.889E-03 | -3.905E-04 |
| 13 | 0 | -2.044E-01 | 6.994E-02 | -1.564E-02 | 1.283E-03 | -5.497E-04 | 2.844E-04 | -4.317E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.55 | mm | 0.0102 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 0.98 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
