# Miniature camera lens, 5 elements, 2.762 mm, f/2.6

- lens: US8902517B2/example-2
- source: US8902517B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.762
- f_number: 2.6
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 2.762 mm at
f/2.6, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.5727 | 0.38 | 1.5302 / 73 | element 1, asphere |
| 2 | -3.2958 | 0.2 | air | asphere |
| 3 | 1.705 | 0.782 | 1.4714 / 76.6 | element 2, asphere |
| 4 | -13.2621 | 0.25 | air | asphere |
| 5 | infinity | 0.265 | air | stop |
| 6 | -2.2679 | 0.34 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -7.1703 | 0.116 | air | asphere |
| 8 | 1.3717 | 0.382 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 2.5419 | 0.428 | air | asphere |
| 10 | 1.1573 | 0.495 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 1.0829 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.000009 | 0 | 4.177059E-02 | 0 | -9.488354E-03 | 0 | 8.477861E-04 | 0 |
| 2 | -0.98827832 | 0 | 2.759216E-02 | 0 | 6.672322E-03 | 0 | -7.698782E-03 | 0 |
| 3 | -0.4113789 | -4.537925E-03 | -2.93708E-02 | -6.051048E-02 | 2.582238E-02 | 2.501082E-02 | -2.644591E-02 | -1.228386E-02 |
| 4 | -1.000009 | 3.631456E-03 | -1.02334E-01 | 3.380568E-02 | 3.227923E-02 | -3.847425E-02 | -3.573858E-02 | -4.126798E-03 |
| 6 | -0.8290582 | 0 | -1.001138E-01 | 0 | 6.048835E-02 | 0 | 5.590983E-01 | 0 |
| 7 | -0.399991 | 0 | -3.986451E-01 | 0 | 3.966991E-01 | 0 | -5.107997E-02 | 0 |
| 8 | -0.9088922 | 0 | -2.551993E-01 | 0 | 2.243743E-01 | 0 | -1.691177E-01 | 0 |
| 9 | -0.8944679 | 0 | 3.542859E-02 | 0 | -5.91547E-02 | 0 | 6.125592E-03 | 0 |
| 10 | -3.979739 | 0 | -1.198902E-01 | 0 | 5.971662E-03 | 0 | 1.040314E-02 | 0 |
| 11 | -2.861075 | 0 | -1.256366E-01 | 0 | 3.843862E-02 | 0 | -9.661319E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.748657E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1.080817E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 6.200243E-04 | -7.309757E-03 | -7.213348E-03 | 7.713196E-03 | 1.074336E-02 | 3.516242E-03 | -1.283934E-02 |
| 4 | 3.220717E-02 | 5.482739E-02 | 6.110615E-02 | -2.205555E-01 | -1.055548E-01 | 2.06321E-01 | 0 |
| 6 | -4.99521E-01 | 0 | -6.467453E+00 | 0 | 1.63036E+01 | 0 | -4.570668E+00 |
| 7 | 9.138137E-02 | 0 | -3.102352E-01 | 0 | -8.231243E-01 | 0 | 1.397278E+00 |
| 8 | -6.964365E-03 | 0 | 5.679982E-02 | 0 | 8.144725E-03 | 0 | -2.77685E-02 |
| 9 | 6.844387E-03 | 0 | -1.294273E-03 | 0 | -2.185979E-03 | 0 | 7.288721E-04 |
| 10 | -1.77651E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 1.033402E-03 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.762 | mm | 0.011 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
