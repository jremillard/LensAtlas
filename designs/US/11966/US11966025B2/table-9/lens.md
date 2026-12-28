# Miniature camera lens, 9 elements, 3.869 mm, f/1.9

- lens: US11966025B2/table-9
- source: US11966025B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.869
- f_number: 1.9
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 3.869 mm at f/1.9, with a
half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.254 | air | stop in the patent, stop |
| 2 | 1.909 | 0.202 | 1.544 / 55.9 | 1 in the patent, element 1, asphere |
| 3 | 1.27 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.395 | 0.493 | 1.544 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 21.512 | 0.08 | air | 4 in the patent, asphere |
| 6 | 3.174 | 0.304 | 1.639 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 1.722 | 0.123 | air | 6 in the patent, asphere |
| 8 | 4.242 | 0.471 | 1.544 / 55.9 | 7 in the patent, element 4, asphere |
| 9 | -28.773 | 0.137 | air | 8 in the patent, asphere |
| 10 | -11.018 | 0.215 | 1.544 / 55.9 | 9 in the patent, element 5, asphere |
| 11 | -10.965 | 0.255 | air | 10 in the patent, asphere |
| 12 | -70.374 | 0.29 | 1.544 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -11.312 | 0.078 | air | 12 in the patent, asphere |
| 14 | -2.957 | 0.178 | 1.639 / 23.5 | 13 in the patent, element 7, asphere |
| 15 | -3.874 | 0.071 | air | 14 in the patent, asphere |
| 16 | 2.169 | 0.656 | 1.544 / 55.9 | 15 in the patent, element 8, asphere |
| 17 | 3.787 | 0.405 | air | 16 in the patent, asphere |
| 18 | 4.854 | 0.414 | 1.535 / 55.7 | 17 in the patent, element 9, asphere |
| 19 | 1.546 | 0.35 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.517 / 64.2 | 19 in the patent |
| 21 | infinity | 0.17 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.89192 | -3.3076E-02 | -5.7148E-03 | 5.8203E-02 | -6.4426E-02 | 4.0032E-02 | -1.3731E-02 | 1.6965E-03 |
| 3 | -1.3744 | -8.5318E-02 | -8.9234E-03 | 8.893E-03 | 8.063E-03 | 1.3673E-02 | 1.1602E-02 | -1.9193E-02 |
| 4 | -0.62759 | -5.4169E-02 | -2.0904E-02 | 3.9442E-03 | 1.0916E-02 | 8.26E-03 | 2.3372E-03 | -3.0459E-03 |
| 5 | 400.46 | -1.2422E-01 | 3.658E-01 | -5.0962E-01 | 3.6704E-01 | -1.5289E-01 | 3.1925E-02 | 1.3371E-02 |
| 6 | -36.778 | -1.7382E-01 | 3.7555E-01 | -5.2767E-01 | 3.7335E-01 | -1.4328E-01 | 3.5755E-02 | 7.1917E-04 |
| 7 | -14.494 | 8.364E-02 | -2.4447E-01 | 4.655E-01 | -5.5035E-01 | 3.2722E-01 | -5.8093E-02 | -8.2302E-03 |
| 8 | -7.5343 | -1.0485E-02 | -2.5286E-02 | 3.2193E-02 | -2.9217E-02 | 2.9511E-02 | -6.0871E-03 | -5.9858E-04 |
| 9 | 384.19 | 1.2967E-02 | -4.2387E-02 | 8.133E-03 | 3.586E-03 | 3.8206E-03 | -1.3008E-03 | -3.6133E-03 |
| 10 | 86.347 | -3.3779E-02 | 3.6413E-02 | -1.5615E-02 | -3.6827E-03 | -9.6614E-04 | -1.9589E-03 | -9.7405E-04 |
| 11 | 70.174 | -5.5648E-02 | 6.5138E-03 | 1.8712E-02 | -1.0831E-02 | -4.678E-03 | 7.7195E-05 | 1.5011E-03 |
| 12 | -95506 | -1.6982E-02 | -5.722E-02 | -2.6235E-02 | 4.541E-03 | 1.0991E-03 | 1.4283E-03 | 1.5313E-03 |
| 13 | 69.417 | -1.0924E-01 | 1.0618E-01 | -1.3148E-01 | -1.249E-01 | 3.1111E-01 | -2.036E-01 | 4.5909E-02 |
| 14 | 1.6651 | -3.8758E-02 | 2.2197E-01 | -4.2509E-01 | 3.9971E-01 | -1.7434E-01 | 2.4196E-02 | 1.4356E-03 |
| 15 | -29.231 | -1.496E-01 | 2.5815E-01 | -3.0956E-01 | 2.1575E-01 | -7.9902E-02 | 1.2198E-02 | -1.0132E-04 |
| 16 | -15.468 | -5.8015E-02 | 5.8168E-02 | -9.8754E-02 | 5.2217E-02 | -1.5611E-02 | 2.8853E-03 | -1.8854E-04 |
| 17 | -27.433 | -1.4223E-02 | 1.6786E-02 | -2.6261E-02 | 1.092E-02 | -1.7466E-03 | 8.7404E-05 | 1.565E-06 |
| 18 | 2.3 | -3.3768E-01 | 1.8428E-01 | -5.864E-02 | 1.3522E-02 | -2.2552E-03 | 2.359E-04 | -1.143E-05 |
| 19 | -2.9944 | -2.3445E-01 | 1.5595E-01 | -7.4024E-02 | 2.2845E-02 | -4.1894E-03 | 4.1039E-04 | -1.6505E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.869 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.0 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
