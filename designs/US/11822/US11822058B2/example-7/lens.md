# Wide-angle lens, 6 elements, 1.04 mm, f/2.44

- lens: US11822058B2/example-7
- source: US11822058B2
- example: Example 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.04
- f_number: 2.44
- half_field_deg: 79.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.04 mm at f/2.44, with a half field of 79.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4805 | 1.544 / 55.93 | element 1, asphere |
| 2 | 0.6024 | 0.4761 | air | asphere |
| 3 | 0.8519 | 0.508 | 1.639 / 23.52 | element 2, asphere |
| 4 | 1.3654 | 0.1932 | air | asphere |
| 5 | infinity | -0.0272 | air | stop |
| 6 | 1.6268 | 0.403 | 1.544 / 55.93 | element 3, asphere |
| 7 | -1.0949 | 0.0798 | air | asphere |
| 8 | -1.8865 | 0.23 | 1.671 / 19.24 | element 4, asphere |
| 9 | 9.2805 | 0.0333 | air | asphere |
| 10 | -22.566 | 0.4 | 1.535 / 55.69 | element 5, asphere |
| 11 | -0.9143 | 0.03 | air | asphere |
| 12 | 1.6666 | 0.5087 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.3797 | 0.3 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.925564E-02 | -1.489892E-02 | 2.080266E-03 | -3.266468E-05 | -2.554786E-05 | 6.13975E-06 | -6.750909E-07 |
| 2 | -1.016862 | 1.850613E-02 | -3.152474E-01 | 2.108819E+00 | -3.530468E+00 | 6.804484E-01 | 1.96844E+00 | -1.008678E+00 |
| 3 | 0 | -2.438335E-01 | -1.367566E-01 | 1.979E+00 | -4.392687E+00 | -3.2901E+00 | 2.381291E+01 | -2.565881E+01 |
| 4 | 0 | 2.793163E-01 | 1.801369E+00 | 6.106182E+00 | 2.617795E+01 | -4.365542E+02 | 1.629976E+03 | 0 |
| 6 | 0 | 3.498566E-01 | -2.722103E+01 | 7.750844E+02 | -1.083796E+04 | 7.200428E+04 | -1.856668E+05 | 0 |
| 7 | 0 | -6.390218E-01 | -4.915093E+00 | 6.364942E+01 | -6.802052E+02 | 3.06465E+03 | -5.256832E+03 | 0 |
| 8 | 10.81619 | -9.885094E-01 | 1.690486E+00 | -3.524127E+00 | -2.547145E+01 | -1.102253E+02 | 8.6928E+02 | 8.360693E+01 |
| 9 | 0 | -5.958257E-01 | 8.677768E-01 | -6.33968E-01 | -1.278834E+00 | 3.304414E-01 | -9.808301E+00 | 2.69977E+01 |
| 10 | 0 | 3.435204E-01 | -2.134236E-01 | -6.415994E-01 | 2.729038E+00 | -1.896232E+00 | -7.310277E+00 | 5.078755E+00 |
| 11 | 0 | 4.03706E-01 | 8.523969E-01 | 1.370713E-01 | 3.326611E-01 | -1.375531E+00 | -3.30482E+00 | 4.523212E+00 |
| 12 | 0 | -4.524146E-01 | 2.734536E-01 | -1.661713E-01 | 1.305815E-01 | -3.134793E-02 | -4.201607E-02 | 6.853848E-03 |
| 13 | -0.04784601 | -3.930506E-01 | 1.381048E-01 | -1.043767E-02 | -4.078286E-02 | 6.705193E-03 | 9.89214E-03 | -4.33008E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 79.9 deg | 1.81 | mm | 0.0362 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
