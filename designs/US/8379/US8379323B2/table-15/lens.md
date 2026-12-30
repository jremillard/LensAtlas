# Miniature camera lens, 6 elements, 4.48 mm, f/2.6

- lens: US8379323B2/table-15
- source: US8379323B2
- example: Example 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: 2.6
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.48 mm at f/2.6, with a
half field of 32.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.571540 | 0.694 | 1.544 / 55.9 | element 1, asphere |
| 2 | 19.230800 | 0.068 | air | asphere |
| 3 | infinity | 0.044 | air | stop |
| 4 | 15.636500 | 0.264 | 1.650 / 21.4 | element 2, asphere |
| 5 | 3.364900 | 0.45 | air | asphere |
| 6 | -5.664500 | 0.338 | 1.634 / 23.8 | element 3, asphere |
| 7 | -12.689400 | 0.124 | air | asphere |
| 8 | 6.787700 | 0.449 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.479800 | 0.2 | air | asphere |
| 10 | 4.509000 | 0.728 | 1.535 / 56.3 | element 5, asphere |
| 11 | -1.424790 | 0.473 | air | asphere |
| 12 | -0.987620 | 0.375 | 1.535 / 56.3 | element 6, asphere |
| 13 | -11.363600 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.557418 | 2.08342E-02 | 3.15755E-02 | -4.52962E-02 | 6.0101E-02 | -3.07497E-02 | 5.2095E-03 | 0 |
| 2 | -1 | -2.52377E-02 | 5.72343E-02 | -1.65851E-02 | -8.79197E-02 | 1.19764E-01 | -4.98156E-02 | 0 |
| 4 | -4.23235 | -8.88907E-02 | 1.50429E-01 | -1.47713E-01 | 1.04206E-01 | -1.05664E-01 | 8.44373E-02 | 0 |
| 5 | -1 | -6.89826E-02 | 1.24953E-01 | -1.15198E-01 | 5.83567E-02 | 3.10189E-02 | -5.02271E-04 | 0 |
| 6 | 3 | -1.83741E-01 | 9.72169E-02 | -2.43416E-01 | 2.1969E-01 | -2.52002E-02 | 2.49912E-04 | 0 |
| 7 | -1 | -1.94096E-01 | 1.26503E-01 | -1.07748E-01 | 7.82111E-02 | -3.67866E-03 | -5.6872E-03 | 0 |
| 8 | -1 | -1.68995E-01 | 8.75257E-02 | 1.14841E-03 | -2.02497E-02 | 8.36953E-03 | -1.89176E-03 | 0 |
| 9 | -40.469 | -1.00854E-01 | 1.1929E-02 | 2.48297E-03 | -6.16442E-04 | -1.81545E-05 | 0 | 0 |
| 10 | -42.9019 | -9.34066E-02 | 9.53857E-03 | 2.73992E-03 | 2.81979E-04 | -1.00438E-04 | 0 | 0 |
| 11 | -0.655485 | 5.62261E-02 | -2.84939E-02 | 3.42447E-02 | -1.1076E-02 | 1.24749E-03 | -1.85043E-05 | 0 |
| 12 | -1.94814 | 6.97433E-02 | -3.50798E-02 | 8.31528E-03 | -6.45311E-04 | 4.29667E-05 | -5.70028E-06 | -7.77512E-07 |
| 13 | -1 | 3.26005E-02 | -2.08667E-02 | 3.40822E-03 | -8.19043E-05 | -3.42784E-05 | -3.82262E-07 | 4.47854E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
