# Miniature camera lens, 7 elements, 8.4 mm, f/2.2

- lens: US9261673B2/example-6
- source: US9261673B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.4
- f_number: 2.2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 8.4 mm at f/2.2, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.658 | 1.1 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -53.073 | -0.069 | air | asphere |
| 3 | infinity | 0.106 | air | stop |
| 4 | 16.879 | 0.38 | 1.6355 / 24 | element 2, asphere |
| 5 | 6.417 | 0.076 | air | asphere |
| 6 | 9.768 | 0.933 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -10.747 | 2.035 | air | asphere |
| 8 | -3.282 | 0.515 | 1.5346 / 56.1 | element 4, asphere |
| 9 | -3.135 | 0.03 | air | asphere |
| 10 | -49.303 | 0.923 | 1.6355 / 24 | element 5, asphere |
| 11 | -27.983 | 0.694 | air | asphere |
| 12 | 8.841 | 1.211 | 1.6355 / 24 | element 6, asphere |
| 13 | 5.141 | 0.767 | air | asphere |
| 14 | 5.521 | 1.198 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 3.529 | 0.68 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.156E-03 | -5.223E-05 | -5.968E-05 | 1.006E-05 | 6.018E-08 | -3.837E-08 | -6.205E-09 |
| 2 | 0 | 1.712E-02 | -1.648E-02 | 5.7E-03 | -9.584E-04 | 3.864E-05 | 9.17E-06 | -9.202E-07 |
| 4 | 0 | 1.915E-02 | -2.128E-02 | 7.442E-03 | -1.369E-03 | 7.994E-05 | 1.026E-05 | -1.252E-06 |
| 5 | 0 | 1.316E-02 | -1.21E-02 | 2.743E-03 | -3.303E-04 | 1.025E-05 | 1.712E-06 | 1.496E-08 |
| 6 | 0 | 1.443E-02 | -7.325E-03 | 1.468E-03 | -1.653E-04 | 9.429E-06 | 3.314E-07 | -5.385E-08 |
| 7 | 0 | -2.92E-03 | -6.142E-04 | 2.006E-04 | -1.681E-05 | -5.885E-07 | -3.186E-07 | 1.411E-08 |
| 8 | 0 | -5.868E-03 | 4.981E-04 | 1.644E-04 | -3.745E-05 | 3.196E-07 | 2.464E-07 | 1.89E-08 |
| 9 | 0 | -2.778E-03 | 5.034E-04 | -1.365E-06 | 3.204E-07 | -1.817E-06 | 6.919E-08 | 2.64E-08 |
| 10 | 0 | -2.145E-03 | -7.136E-04 | -7.507E-05 | 4.838E-06 | -8.803E-07 | -5.411E-08 | -3.818E-09 |
| 11 | 0 | -1.111E-03 | -4.709E-04 | 1.734E-06 | -1.459E-06 | 5.712E-08 | 7.257E-09 | 2.782E-10 |
| 12 | 0 | -4.802E-03 | 2.466E-05 | -1.921E-07 | 1.754E-07 | 5.647E-09 | 6.112E-10 | -6.96E-11 |
| 13 | 0 | -6.235E-03 | 6.105E-05 | 2.172E-06 | -1.096E-07 | 3.182E-09 | -5.783E-11 | -4.904E-12 |
| 14 | 0 | -1.286E-02 | 4.059E-04 | -7.829E-07 | 4.146E-08 | -4.337E-09 | -4.785E-10 | 1.473E-11 |
| 15 | -3.781 | -5.334E-03 | 2.322E-04 | -9.022E-06 | 1.882E-07 | 9.396E-09 | -5.765E-10 | 8.14E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
