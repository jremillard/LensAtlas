# Miniature camera lens, 5 elements, 4.23 mm, f/3.3

- lens: US8451545B2/embodiment-4
- source: US8451545B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 3.3
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.23 mm at f/3.3, with a
half field of 33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.115 | air | stop |
| 2 | 1.692563 | 0.526 | 1.535 / 56.3 | element 1, asphere |
| 3 | 11.121373 | 0.103 | air | asphere |
| 4 | 3.034228 | 0.262 | 1.633 / 23.4 | element 2, asphere |
| 5 | 1.708375 | 0.504 | air | asphere |
| 6 | -175.07868 | 0.412 | 1.535 / 56.3 | element 3, asphere |
| 7 | -7.417758 | 0.69 | air | asphere |
| 8 | 50 | 0.96 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.924454 | 0.212 | air | asphere |
| 10 | -0.967772 | 0.431 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.220075 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.362 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.864088 | -1.28569E-02 | -1.33309E-03 | 3.63338E-02 | -8.91984E-02 | 7.33844E-02 | 6.3708E-03 |
| 3 | -45.8599 | -5.77372E-02 | 1.14838E-01 | 8.52022E-02 | -2.02564E-01 | -4.35565E-01 | 8.27201E-01 |
| 4 | -0.033865 | -2.09549E-01 | 3.01719E-01 | -1.76475E-01 | -3.33498E-01 | 4.48465E-01 | -2.39055E-02 |
| 5 | 1.98002 | -2.03117E-01 | 2.05725E-01 | -2.47215E-01 | 7.3391E-02 | -2.21802E-02 | 1.44922E-02 |
| 6 | 50 | -7.59005E-02 | 5.85643E-03 | 5.54235E-02 | -3.25023E-02 | 1.99915E-02 | -4.66865E-03 |
| 7 | 5.93129 | -8.54209E-02 | 1.70799E-02 | -7.2299E-03 | 1.20566E-02 | 4.15047E-04 | -5.4599E-05 |
| 8 | 45.7617 | -9.00664E-02 | 2.2819E-02 | -1.62626E-02 | 1.63212E-03 | 1.14987E-03 | -2.26131E-04 |
| 9 | -3.64824 | -8.16794E-02 | 3.27492E-02 | -1.20968E-02 | 8.62941E-04 | 5.01526E-04 | -2.03652E-05 |
| 10 | -5.04303 | -3.60234E-02 | 3.16828E-03 | 1.71655E-03 | -2.13999E-04 | 8.83016E-06 | -1.57191E-06 |
| 11 | -0.180045 | -5.14646E-02 | 5.91053E-03 | -7.72595E-04 | 2.83937E-05 | 4.63551E-06 | -4.80753E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.69 | mm | 0.0535 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.48 | mm | 0.116 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.71 | mm | 0.0137 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.34 | mm | 0.0107 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
