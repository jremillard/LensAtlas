# Miniature camera lens, 8 elements, 7.575 mm, f/2.22

- lens: US12455434B2/example-8
- source: US12455434B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.575
- f_number: 2.22
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Image pickup lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 7.575 mm at f/2.22, with a half field
of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.318 | air | stop |
| 2 | 2.626 | 0.661 | 1.544 / 56.44 | element 1, asphere |
| 3 | 7.7 | 0.045 | air | asphere |
| 4 | 3.865 | 0.235 | 1.671 / 19.24 | element 2, asphere |
| 5 | 2.827 | 0.24 | air | asphere |
| 6 | 6.055 | 0.664 | 1.544 / 56.44 | element 3, asphere |
| 7 | 25.932 | 0.664 | air | asphere |
| 8 | -33.767 | 0.287 | 1.544 / 56.44 | element 4, asphere |
| 9 | -43.134 | 0.925 | air | asphere |
| 10 | -4.531 | 0.282 | 1.671 / 19.24 | element 5, asphere |
| 11 | -4.863 | 0.053 | air | asphere |
| 12 | -10.64 | 0.528 | 1.535 / 55.69 | element 6, asphere |
| 13 | -59.985 | 0.159 | air | asphere |
| 14 | 6.76 | 0.482 | 1.535 / 55.69 | element 7, asphere |
| 15 | 5.857 | 0.137 | air | asphere |
| 16 | 2.471 | 0.689 | 1.535 / 55.69 | element 8, asphere |
| 17 | 2.032 | 0.4 | air | asphere |
| 18 | infinity | 0.21 | 1.517 / 64.2 |  |
| 19 | infinity | 1.397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.7894798 | 2.187424E-03 | 4.836847E-03 | -1.016307E-04 | -6.514145E-03 | 8.256604E-03 | -4.948544E-03 | 1.612745E-03 |
| 3 | 0 | -2.257754E-02 | 4.627302E-02 | -3.555768E-02 | 8.86818E-03 | 8.247677E-03 | -8.521359E-03 | 3.502239E-03 |
| 4 | -1.130651 | -4.569648E-02 | 5.229756E-02 | -4.233699E-02 | 1.406286E-02 | 6.570603E-03 | -8.385067E-03 | 3.498121E-03 |
| 5 | -3.321557 | -5.721946E-03 | 1.61217E-02 | -3.353139E-02 | 5.8453E-02 | -6.36104E-02 | 4.274878E-02 | -1.699102E-02 |
| 6 | 0 | 2.139882E-02 | -1.649505E-02 | 3.057094E-02 | -2.190177E-02 | 3.291001E-03 | 6.578589E-03 | -4.79786E-03 |
| 7 | 0 | -5.495915E-03 | 2.807159E-02 | -5.748246E-02 | 7.225053E-02 | -5.13762E-02 | 1.90975E-02 | -2.156879E-03 |
| 8 | 0 | -4.60711E-02 | 2.984651E-03 | -1.158149E-02 | 1.430794E-02 | -9.411554E-03 | 1.199273E-03 | 2.121981E-03 |
| 9 | 0 | -4.333226E-02 | 1.066593E-02 | -8.484502E-03 | -6.694821E-03 | 1.906652E-02 | -1.664668E-02 | 7.495849E-03 |
| 10 | 0 | -7.413701E-02 | 4.251289E-02 | -1.869165E-02 | -1.115631E-03 | 6.980483E-03 | -4.007749E-03 | 1.007859E-03 |
| 11 | 0 | -7.08322E-02 | 4.851381E-02 | -2.652446E-02 | 4.898533E-03 | 3.375055E-03 | -2.487609E-03 | 6.954686E-04 |
| 12 | 0 | 3.044451E-02 | -6.47349E-04 | -1.326786E-02 | 8.012377E-03 | -2.662125E-03 | 5.704404E-04 | -8.132845E-05 |
| 13 | 0 | -1.857094E-03 | 1.617743E-02 | -9.973522E-03 | 2.421921E-03 | -2.288408E-04 | -1.647119E-05 | 6.105713E-06 |
| 14 | -0.1655375 | -2.558509E-02 | 1.006031E-02 | -6.607526E-03 | 2.217446E-03 | -4.585846E-04 | 5.898945E-05 | -4.487324E-06 |
| 15 | 0 | -2.872437E-03 | -2.114256E-03 | -1.539477E-03 | 7.344383E-04 | -1.543798E-04 | 1.813688E-05 | -1.208834E-06 |
| 16 | -1.185903 | -1.025527E-01 | 3.080702E-02 | -7.603152E-03 | 1.256615E-03 | -1.310195E-04 | 8.550576E-06 | -3.398538E-07 |
| 17 | -4.688516 | -5.195292E-02 | 1.29014E-02 | -2.665344E-03 | 3.707328E-04 | -3.272975E-05 | 1.818428E-06 | -6.210307E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.745124E-04 | 1.869606E-05 |
| 3 | -7.270678E-04 | 6.176401E-05 |
| 4 | -7.031838E-04 | 5.677106E-05 |
| 5 | 3.632925E-03 | -3.216324E-04 |
| 6 | 1.312491E-03 | -1.304998E-04 |
| 7 | -6.645505E-04 | 1.653595E-04 |
| 8 | -1.165998E-03 | 1.851254E-04 |
| 9 | -1.747217E-03 | 1.676287E-04 |
| 10 | -1.028962E-04 | 1.14843E-06 |
| 11 | -9.298546E-05 | 4.929084E-06 |
| 12 | 6.862196E-06 | -2.428144E-07 |
| 13 | -5.527009E-07 | 1.767464E-08 |
| 14 | 1.837032E-07 | -3.124579E-09 |
| 15 | 4.267634E-08 | -6.193678E-10 |
| 16 | 7.54617E-09 | -7.203295E-11 |
| 17 | 1.195999E-09 | -9.90324E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.575 | mm | 0.0303 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.4 deg | 5.8 | mm | 0.116 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
