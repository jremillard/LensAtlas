# Miniature camera lens, 9 elements, 5.098 mm, f/2.2

- lens: US11796771B2/embodiment-1
- source: US11796771B2
- example: Embodiment 1, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.098
- f_number: 2.2
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 5.098 mm at f/2.2, with a
half field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.008 | air | stop in the patent, stop |
| 2 | 66.439 | 0.296 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 6.004 | 0.072 | air | 2 in the patent, asphere |
| 4 | 3.25 | 0.386 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 6.129 | 0.173 | air | 4 in the patent, asphere |
| 6 | 7.171 | 0.583 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | -4.813 | 0.033 | air | 6 in the patent, asphere |
| 8 | -5.223 | 0.574 | 1.661 / 20.53 | 7 in the patent, element 4, asphere |
| 9 | -268.691 | 0.27 | air | 8 in the patent, asphere |
| 10 | -14.889 | 0.503 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -8.539 | 0.05 | air | 10 in the patent, asphere |
| 12 | 16.408 | 0.33 | 1.661 / 20.53 | 11 in the patent, element 6, asphere |
| 13 | 18.939 | 0.873 | air | 12 in the patent, asphere |
| 14 | -2.322 | 0.708 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | -1.103 | 0.035 | air | 14 in the patent, asphere |
| 16 | 2.2 | 0.425 | 1.5661 / 37.71 | 15 in the patent, element 8, asphere |
| 17 | 0.965 | 0.126 | air | 16 in the patent, asphere |
| 18 | 1.615 | 0.65 | 1.5444 / 55.82 | 17 in the patent, element 9, asphere |
| 19 | 1.68 | 1.5 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.7 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 24.75 | 2.1422E-02 | -1.4402E-02 | 5.7142E-02 | -1.695E-01 | 2.6975E-01 | -2.6146E-01 | 1.5332E-01 |
| 3 | -99 | -4.7881E-02 | 1.7374E-01 | -4.8513E-01 | 1.0612E+00 | -1.7088E+00 | 1.8102E+00 | -1.1779E+00 |
| 4 | 3.5788 | -1.4725E-01 | 1.3967E-01 | -1.633E-01 | 1.4095E-01 | -1.297E-01 | 1.4081E-01 | -1.1117E-01 |
| 5 | -99 | -2.0815E-02 | -2.0843E-02 | -4.0264E-02 | 2.1092E-01 | -4.1593E-01 | 4.7588E-01 | -3.1431E-01 |
| 6 | -54.986 | -2.3523E-02 | -3.3346E-02 | 3.6104E-02 | -9.6555E-02 | 1.0942E-01 | -5.6119E-02 | 1.0888E-02 |
| 7 | 7.439 | -8.8344E-02 | 3.769E-03 | 7.5676E-02 | -1.2077E-01 | 9.6805E-02 | -4.085E-02 | 7.1505E-03 |
| 8 | 6.6379 | -1.0108E-01 | 3.3659E-02 | 1.4305E-02 | 1.1857E-02 | -5.9119E-02 | 7.021E-02 | -4.4466E-02 |
| 9 | -99 | -3.0461E-02 | -1.7593E-02 | 1.5913E-02 | -3.5244E-03 | -2.4023E-03 | 1.4399E-03 | -2.2317E-04 |
| 10 | 20.568 | 2.6023E-02 | -3.5048E-02 | 3.9347E-03 | 8.8869E-03 | -5.2513E-03 | 1.3621E-03 | -1.5068E-04 |
| 11 | 19.474 | -2.6242E-02 | 6.3879E-02 | -7.3941E-02 | 3.9821E-02 | -1.2504E-02 | 2.2043E-03 | -1.6319E-04 |
| 12 | 58.642 | -6.4216E-02 | 2.547E-02 | -1.4062E-02 | 6.984E-03 | -9.6537E-03 | 8.2846E-03 | -3.6547E-03 |
| 13 | 98.898 | -2.9026E-02 | -1.8562E-02 | 2.0141E-02 | -9.6423E-03 | 9.0232E-04 | 1.2568E-03 | -6.31E-04 |
| 14 | -14.513 | -4.5116E-02 | 1.151E-02 | -3.3256E-03 | 9.2064E-04 | -1.0426E-04 | 0 | 0 |
| 15 | -5.2043 | -8.2081E-02 | 3.8754E-02 | -1.2525E-02 | 2.5774E-03 | -2.0822E-04 | 0 | 0 |
| 16 | -2.4135 | -1.2351E-01 | 9.0136E-02 | -4.0935E-02 | 1.201E-02 | -2.3491E-03 | 3.028E-04 | -2.4529E-05 |
| 17 | -5.1199 | -2.0718E-02 | 1.0928E-02 | -3.5284E-03 | 2.8161E-04 | 1.0775E-04 | -3.4037E-05 | 4.2103E-06 |
| 18 | -3.4716 | 3.6156E-02 | -3.4612E-02 | 1.4331E-02 | -3.8772E-03 | 7.1753E-04 | -8.9257E-05 | 7.032E-06 |
| 19 | -1.0115 | -3.4342E-02 | -2.1934E-03 | 2.1045E-03 | -4.5343E-04 | 5.3217E-05 | -3.8208E-06 | 1.6885E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.008E-02 | 6.9969E-03 |
| 3 | 4.2558E-01 | -6.5253E-02 |
| 4 | 4.8146E-02 | -8.5526E-03 |
| 5 | 1.1131E-01 | -1.6428E-02 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 1.5054E-02 | -2.1268E-03 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 8.148E-04 | -7.1983E-05 |
| 13 | 1.2471E-04 | -9.1918E-06 |
| 14 | 0 | 0 |
| 15 | 0 | 0 |
| 16 | 1.128E-06 | -2.2452E-08 |
| 17 | -2.4816E-07 | 5.7268E-09 |
| 18 | -3.133E-07 | 5.9731E-09 |
| 19 | -4.2571E-09 | 4.7114E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.098 | mm | 0.0204 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.7 deg | 4.443 | mm | 0.0889 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
