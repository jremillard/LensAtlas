# Miniature camera lens, 6 elements, 3.779 mm, f/2.14

- lens: US11378777B2/embodiment-3
- source: US11378777B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.779
- f_number: 2.14
- half_field_deg: 40.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.779 mm at f/2.14, with a half field
of 40.55 degrees.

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
- Half field: 40.555 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 3.92 | 0.276 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 5.272 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.774 | 0.25 | 1.651 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 1.673 | 0.2 | air | 4 in the patent, asphere |
| 6 | 7.08 | 0.24 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 3.326 | 0.045 | air | 6 in the patent, asphere |
| 8 | 2.74 | 0.561 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -7.07 | 1.072 | air | 8 in the patent, asphere |
| 10 | -8.982 | 0.532 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.103 | 0.317 | air | 10 in the patent, asphere |
| 12 | -18.934 | 0.41 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.117 | 1.047 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.65073 | 5.836E-02 | 1.175E-01 | -2.2393E-01 | -6.3614E-01 | 2.7976E+00 | -3.4987E+00 | 1.5031E+00 |
| 3 | -1.0039 | 6.8186E-02 | -8.3361E-02 | -2.951E-01 | 1.8503E+00 | -3.8668E+00 | 3.6863E+00 | -1.342E+00 |
| 4 | -0.195 | -1.4525E-01 | -1.0357E-01 | 1.2689E-01 | -6.2696E-02 | -1.2048E-01 | 1.6302E-01 | -9.7454E-02 |
| 5 | -0.66794 | -1.541E-01 | -2.8416E-02 | -2.1314E-02 | 1.9798E-02 | -1.7376E-02 | -2.0442E-02 | 1.245E-02 |
| 6 | -54.021 | -3.0924E-02 | -4.7035E-02 | -1.7136E-02 | -5.3923E-03 | 3.1645E-03 | 4.1749E-03 | -9.6304E-03 |
| 7 | -3.8553 | -5.5491E-02 | -8.5767E-03 | -7.4896E-04 | 2.0191E-03 | 2.8885E-04 | -2.8665E-03 | -6.7581E-04 |
| 8 | -4.4358 | -3.285E-02 | 8.2787E-03 | -2.5073E-03 | 1.2729E-03 | 1.18E-03 | -1.309E-03 | 2.8726E-04 |
| 9 | -2.6174 | -3.1403E-02 | -9.3213E-03 | -3.2872E-03 | 4.3878E-03 | -1.8952E-04 | 4.9754E-04 | 1.8452E-04 |
| 10 | -0.90987 | -2.6983E-02 | 7.5245E-03 | 2.606E-03 | -7.6612E-04 | -5.9665E-04 | -7.1511E-05 | 7.5159E-05 |
| 11 | -4.0797 | -4.1012E-02 | 2.5625E-02 | 2.3198E-03 | -6.9856E-04 | -3.0522E-04 | -4.467E-05 | 2.5926E-05 |
| 12 | 0 | -1.0801E-02 | -1.921E-03 | 1.2053E-03 | -1.3613E-05 | -1.6906E-05 | -2.051E-06 | 3.6486E-07 |
| 13 | -5.8386 | -2.4302E-02 | 3.7634E-03 | -3.4838E-04 | -1.4537E-06 | 2.311E-06 | -1.8974E-08 | -1.1799E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.779 | mm | 0.0151 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.555 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
