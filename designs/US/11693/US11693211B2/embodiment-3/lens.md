# Miniature camera lens, 5 elements, 3.792 mm, f/2.2

- lens: US11693211B2/embodiment-3
- source: US11693211B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.792
- f_number: 2.2
- half_field_deg: 39.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.792 mm at f/2.2, with a
half field of 39.56 degrees.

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
- Half field: 39.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.261 | air | stop in the patent, stop |
| 2 | 1.293 | 0.541 | 1.5446 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 22.753 | 0.051 | air | 2 in the patent, asphere |
| 4 | 12.548 | 0.215 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.627 | 0.444 | air | 4 in the patent, asphere |
| 6 | -8.108 | 0.244 | 1.6614 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | -8.927 | 0.478 | air | 6 in the patent, asphere |
| 8 | -12.468 | 0.596 | 1.5446 / 56.04 | 7 in the patent, element 4, asphere |
| 9 | -1.257 | 0.361 | air | 8 in the patent, asphere |
| 10 | -1.518 | 0.279 | 1.5444 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | 3.053 | 0.4 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.382 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.38517 | -1.6972E-02 | 1.265E-01 | -4.0167E-01 | 6.8014E-01 | -9.7225E-01 | 7.8384E-01 | -3.5007E-01 |
| 3 | 90.011 | -2.7127E-02 | -2.2077E-01 | 1.1309E+00 | -3.0733E+00 | 4.2097E+00 | -3.2124E+00 | 1.0923E+00 |
| 4 | 59.033 | 2.57E-02 | 1.1455E-01 | 1.0194E-01 | -2.5828E-01 | -3.7123E-01 | 9.508E-01 | -3.5001E-01 |
| 5 | 9.2962 | -7.0547E-02 | 1.1925E+00 | -6.2743E+00 | 2.0963E+01 | -4.1933E+01 | 4.5851E+01 | -2.1399E+01 |
| 6 | 35.655 | -2.5328E-01 | 4.5497E-01 | -3.4057E+00 | 1.3097E+01 | -2.5856E+01 | 2.6243E+01 | -1.0887E+01 |
| 7 | 53.981 | -2.0843E-01 | -5.3239E-02 | 4.0933E-01 | -7.6489E-01 | 1.0456E+00 | -6.698E-01 | 1.4298E-01 |
| 8 | 25.149 | -8.0853E-02 | 6.1912E-02 | -1.2982E-01 | 1.3265E-01 | -6.0942E-02 | 1.3142E-02 | -1.0905E-03 |
| 9 | -0.98815 | 2.3952E-01 | -2.2685E-01 | 1.8183E-01 | -9.205E-02 | 2.7484E-02 | -4.4513E-03 | 2.9987E-04 |
| 10 | -10.902 | -6.3171E-02 | 3.0124E-02 | -5.6924E-03 | 7.8081E-04 | -1.3853E-04 | 1.954E-05 | -1.1346E-06 |
| 11 | -15.143 | -7.6926E-02 | 3.5536E-02 | -1.4818E-02 | 3.7999E-03 | -5.9588E-04 | 5.4444E-05 | -2.1826E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.792 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.56 deg | 3.24 | mm | 0.0648 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Surface 8, A16 is printed -1.0905E-04 and used as -1.0905E-03. As printed the light spot is 4
  times larger.
