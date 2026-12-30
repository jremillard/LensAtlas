# Miniature camera lens, 6 elements, 3.25 mm, f/2.08

- lens: US8830594B1/embodiment-6
- source: US8830594B1
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.25
- f_number: 2.08
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.25 mm at f/2.08, with a half field of
42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.164 | air | stop |
| 2 | 1.797 | 0.389 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.546 | 0.159 | air | asphere |
| 4 | 1.947 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.906 | 0.24 | air | asphere |
| 6 | -100 | 0.725 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.603 | 0.145 | air | asphere |
| 8 | -0.747 | 0.439 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.519 | 0.025 | air | asphere |
| 10 | 1.932 | 0.522 | 1.544 / 55.9 | element 5, asphere |
| 11 | 13.541 | 0.102 | air | asphere |
| 12 | 1.533 | 0.491 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.026 | 0.6 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0448 | -1.4762E-02 | -7.1968E-02 | 4.1607E-01 | -1.2418E+00 | 1.6585E+00 | -9.6108E-01 | 0 |
| 3 | 6.3222 | -1.4757E-01 | 3.23E-02 | -2.7396E-02 | -2.4487E-01 | 2.5624E-01 | -2.7911E-01 | 0 |
| 4 | -0.32528 | -1.9979E-01 | -4.2647E-01 | 1.5508E+00 | -3.6755E+00 | 4.1782E+00 | -2.1325E+00 | 0 |
| 5 | -2.5993 | -5.9899E-02 | -2.3586E-01 | 4.27E-01 | -5.0443E-01 | 3.0869E-01 | -1.2006E-01 | 0 |
| 6 | -50 | -4.8601E-02 | 1.3391E-01 | -5.2906E-01 | 7.4068E-01 | -5.6201E-01 | 1.772E-01 | 0 |
| 7 | -2.5143 | -1.3214E-01 | 5.7407E-02 | 5.9123E-02 | -1.8868E-01 | 1.0685E-01 | 9.1544E-04 | 0 |
| 8 | -1.4977 | 1.3567E-01 | -2.019E-01 | 4.313E-01 | -4.4782E-01 | 2.6414E-01 | -6.8539E-02 | 0 |
| 9 | -1.0105 | -6.4033E-02 | 1.3916E-01 | -1.1851E-01 | 1.1078E-01 | -5.0069E-02 | 7.7839E-03 | 0 |
| 10 | -11.337 | 7.3038E-02 | -1.0568E-01 | 1.6839E-02 | 2.4936E-02 | -1.9072E-02 | 5.5879E-03 | -5.9566E-04 |
| 11 | -37.892 | 2.3079E-01 | -2.9954E-01 | 1.6039E-01 | -5.1017E-02 | 9.6524E-03 | -9.1929E-04 | 2.7992E-05 |
| 12 | -6.2123 | -1.3905E-01 | -1.7286E-02 | 3.8635E-02 | -1.311E-02 | 2.0604E-03 | -1.588E-04 | 4.8041E-06 |
| 13 | -3.759 | -1.3469E-01 | 4.8982E-02 | -6.7292E-03 | -7.422E-04 | 3.6564E-04 | -4.4271E-05 | 1.8506E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.013 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
