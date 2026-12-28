# Miniature camera lens, 8 elements, 6.704 mm, f/2.48

- lens: US12000985B2/embodiment-2
- source: US12000985B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.704
- f_number: 2.48
- half_field_deg: 23.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 6.704 mm at f/2.48, with a
half field of 23.25 degrees.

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
- Half field: 23.255 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.434 | air | stop in the patent, stop |
| 2 | 2.243 | 0.768 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -13.995 | 0.025 | air | 2 in the patent, asphere |
| 4 | -46.162 | 0.334 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 10.007 | 0.05 | air | 4 in the patent, asphere |
| 6 | 4.739 | 0.23 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 2.123 | 0.1 | air | 6 in the patent, asphere |
| 8 | 2.773 | 0.221 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 3.152 | 0.056 | air | 8 in the patent, asphere |
| 10 | 1715660.779 | 0.241 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 1898626.917 | 0.611 | air | 10 in the patent, asphere |
| 12 | 6.565 | 0.427 | 1.67 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -40.049 | 1.156 | air | 12 in the patent, asphere |
| 14 | -6.029 | 0.83 | 1.67 / 19.39 | 13 in the patent, element 7, asphere |
| 15 | 23.484 | 0.094 | air | 14 in the patent, asphere |
| 16 | 3.77 | 0.484 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 2.883 | 0.3 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.863 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.19216 | -4.9643E-04 | 1.5224E-03 | -7.4486E-04 | 4.6128E-03 | -8.8449E-03 | 1.0042E-02 | -6.3984E-03 |
| 3 | 59.839 | -2.1455E-03 | 6.6208E-02 | -1.7695E-01 | 2.7611E-01 | -2.6484E-01 | 1.5998E-01 | -5.8003E-02 |
| 4 | 99 | 1.2555E-02 | 2.0121E-02 | -1.2611E-01 | 2.3493E-01 | -2.5189E-01 | 1.6914E-01 | -6.77E-02 |
| 5 | -73.861 | 6.4453E-02 | -2.6325E-01 | 4.5474E-01 | -3.5925E-01 | -1.0795E-01 | 4.7174E-01 | -3.9627E-01 |
| 6 | -93.463 | 6.7766E-02 | -4.203E-01 | 7.6673E-01 | -5.8574E-01 | -2.4374E-01 | 8.8148E-01 | -7.4799E-01 |
| 7 | -13.713 | 7.5628E-02 | -3.7257E-02 | -1.1034E-02 | 6.7306E-02 | -1.0262E-01 | 1.3375E-01 | -1.4138E-01 |
| 8 | -21.419 | 1.0968E-02 | 1.5679E-02 | 1.9425E-01 | -1.1071E+00 | 2.2951E+00 | -2.4933E+00 | 1.5358E+00 |
| 9 | -12.588 | -7.3451E-03 | -1.165E-01 | 4.7251E-01 | -1.2025E+00 | 2.001E+00 | -2.1216E+00 | 1.4232E+00 |
| 10 | 99 | 1.9233E-01 | -2.9828E-01 | 5.3349E-01 | -5.3196E-01 | 2.7479E-01 | -1.3973E-01 | 1.7783E-01 |
| 11 | -99.389 | 1.3862E-01 | -1.1565E-01 | 1.6213E-01 | -1.3199E-01 | 5.7523E-02 | -1.0039E-01 | 1.6316E-01 |
| 12 | -9.603 | 1.0161E-02 | -1.0994E-02 | 1.754E-02 | -1.089E-02 | -5.3951E-04 | 6.7385E-03 | -5.7912E-03 |
| 13 | 96.871 | -5.8875E-03 | -6.8778E-03 | 1.2588E-02 | -1.1071E-02 | 7.997E-03 | -4.7055E-03 | 1.5474E-03 |
| 14 | 14.599 | -3.9721E-03 | -3.5724E-02 | 2.3406E-02 | -1.1004E-02 | 1.3669E-04 | 3.1734E-03 | -1.8324E-03 |
| 15 | -99 | 5.0558E-04 | -3.0778E-02 | 3.5517E-02 | -2.4878E-02 | 1.085E-02 | -2.9384E-03 | 4.811E-04 |
| 16 | -29.354 | -5.7641E-02 | -2.2494E-02 | 5.3793E-02 | -3.9973E-02 | 1.6694E-02 | -4.2249E-03 | 6.4287E-04 |
| 17 | -14.219 | -6.4978E-02 | 9.9596E-03 | 6.6426E-03 | -6.5411E-03 | 2.7146E-03 | -6.6062E-04 | 9.7274E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.1913E-03 | -3.1293E-04 |
| 3 | 1.0993E-02 | -7.4746E-04 |
| 4 | 1.3976E-02 | -9.8726E-04 |
| 5 | 1.4829E-01 | -2.148E-02 |
| 6 | 2.9073E-01 | -4.4513E-02 |
| 7 | 8.9471E-02 | -2.4482E-02 |
| 8 | -5.0066E-01 | 6.4249E-02 |
| 9 | -5.5222E-01 | 9.4139E-02 |
| 10 | -1.379E-01 | 3.7131E-02 |
| 11 | -1.0802E-01 | 2.5283E-02 |
| 12 | 2.3104E-03 | -3.8525E-04 |
| 13 | -1.3266E-04 | -4.4189E-05 |
| 14 | 4.1529E-04 | -3.3342E-05 |
| 15 | -4.3677E-05 | 1.6887E-06 |
| 16 | -5.4251E-05 | 1.9553E-06 |
| 17 | -8.0546E-06 | 2.8862E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.704 | mm | 0.0268 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.255 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
