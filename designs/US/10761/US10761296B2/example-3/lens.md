# Miniature camera lens, 4 elements, 4.3 mm, f/2.8

- lens: US10761296B2/example-3
- source: US10761296B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.8
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.3 mm at f/2.8, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -6.2678 | 0.6522 | 1.544 / 55.57 | element 1, asphere |
| 3 | -1.9577 | 0.7961 | air | asphere |
| 4 | -11.4379 | 0.5544 | 1.65 / 21.54 | element 2, asphere |
| 5 | 6.9488 | 0.1692 | air | asphere |
| 6 | -6.1818 | 2.6632 | 1.535 / 55.66 | element 3, asphere |
| 7 | -1.4214 | 0.05 | air | asphere |
| 8 | 2.1325 | 0.7907 | 1.65 / 21.54 | element 4, asphere |
| 9 | 1.088 | 1.3 | air | asphere |
| 10 | infinity | 0.665 | 1.517 / 64.17 |  |
| 11 | infinity | 0.5314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.8317E-02 | -7.239842E-02 | -1.575512E-02 | 3.588831E-01 | -7.808087E-01 | 4.867046E-01 |
| 3 | -0.03568617 | -6.44267E-02 | -9.360713E-04 | -6.523585E-03 | 2.742324E-03 | -1.904307E-02 | 1.033722E-02 |
| 4 | 0 | -1.213829E-01 | 3.690383E-02 | -7.947931E-05 | -1.751293E-04 | -1.124709E-03 | 2.439569E-04 |
| 5 | 5.23146 | -7.882346E-02 | 2.712146E-02 | -6.423773E-03 | 1.902222E-03 | -4.220861E-04 | 2.631703E-05 |
| 6 | 0 | 4.289937E-02 | -2.677325E-02 | 1.110372E-02 | -2.302521E-03 | 2.375369E-04 | -1.490994E-05 |
| 7 | -0.921597 | 4.353666E-02 | -1.235683E-02 | 2.186972E-03 | -1.711561E-04 | -1.038282E-05 | 1.913433E-06 |
| 8 | -6.540795 | -1.385346E-03 | -5.059885E-03 | 9.792584E-04 | -7.775692E-05 | -9.586614E-07 | 1.624207E-07 |
| 9 | -3.259852 | -1.866002E-02 | 1.602263E-03 | -1.054759E-05 | -1.474421E-05 | 9.86326E-07 | -1.457321E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.7 deg | 3.3 | mm | 0.066 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
