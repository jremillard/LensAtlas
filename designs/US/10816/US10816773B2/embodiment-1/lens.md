# Miniature camera lens, 6 elements, 3.634 mm, f/2.05

- lens: US10816773B2/embodiment-1
- source: US10816773B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.634
- f_number: 2.05
- half_field_deg: 38.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.634 mm at f/2.05, with a half field
of 38.59 degrees.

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
- Half field: 38.585 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.825 | 0.215 | 1.893 / 20.36 | 1 in the patent, element 1, asphere |
| 3 | 1.386 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.308 | 0.54 | 1.545 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 8.013 | 0.188 | air | 4 in the patent, asphere |
| 6 | 2.642 | 0.22 | 1.661 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.59 | 0.355 | air | 6 in the patent, asphere |
| 8 | -5.224 | 0.384 | 1.535 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.246 | 0.403 | air | 8 in the patent, asphere |
| 10 | -0.92 | 0.284 | 1.671 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.103 | 0.035 | air | 10 in the patent, asphere |
| 12 | 2.273 | 0.942 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | 1.439 | 0.791 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36276 | -1.0789E-01 | 3.968E-02 | -3.6414E-02 | -2.1303E-02 | -3.9348E-03 | 9.6763E-02 | -6.5622E-02 |
| 3 | -3.0049 | -1.5915E-01 | 1.7437E-01 | -3.6367E-02 | -2.5519E-01 | 1.1111E-01 | 3.789E-01 | -3.0066E-01 |
| 4 | 0.57564 | -2.8777E-01 | 2.9837E-01 | -2.1895E-01 | -1.5917E-01 | 1.4905E-01 | 1.833E-01 | -2.2769E-01 |
| 5 | -299.56 | -3.2533E-02 | -1.9002E-03 | -4.0616E-02 | -1.4177E-02 | 2.5474E-02 | -4.2843E-02 | 3.3801E-02 |
| 6 | -3.6619 | -1.8697E-01 | -2.4838E-02 | -5.6097E-02 | 7.448E-02 | -3.0925E-03 | -1.0717E-01 | 1.5324E-01 |
| 7 | -2.8254 | -1.0761E-01 | -7.3907E-02 | 5.4075E-02 | 6.9822E-02 | -7.9093E-02 | -9.2119E-02 | 1.4025E-01 |
| 8 | 0 | -1.1741E-01 | -4.0373E-03 | 7.9888E-03 | -1.2462E-02 | 4.9107E-03 | 9.2119E-03 | -2.9027E-02 |
| 9 | 2.6812 | -1.0732E-01 | 5.5726E-02 | 1.8919E-02 | 1.4695E-03 | 5.5412E-03 | 5.0616E-03 | 1.715E-03 |
| 10 | -3.9799 | -8.1667E-02 | -4.5123E-04 | -8.9397E-04 | -1.7656E-04 | -1.8829E-03 | -1.5388E-03 | 5.4713E-04 |
| 11 | -3.0769 | 2.1488E-03 | -2.6598E-02 | 1.4236E-03 | 1.1697E-03 | 4.9493E-04 | 2.1612E-04 | -6.0325E-05 |
| 12 | -16.201 | -9.2293E-02 | 1.6584E-02 | -9.16E-06 | -9.7225E-05 | 1.6249E-06 | -2.7397E-06 | 2.8218E-07 |
| 13 | -7.5887 | -4.1634E-02 | 8.1604E-03 | -1.1835E-03 | 6.8924E-05 | -1.7615E-06 | 2.3168E-07 | 1.7438E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.634 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.585 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
