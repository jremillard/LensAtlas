# Miniature camera lens, 5 elements, 5.03 mm, f/2.02

- lens: US12044826B2/table-28
- source: US12044826B2
- example: Table 28, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.03
- f_number: 2.02
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly having specified relationship of focal length to field of view". It has 5 elements and 10
aspheric surfaces. The focal length is 5.03 mm at f/2.02, with a half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4466 behind surface 1, as printed in the patent.
- F-number 2.02 (focal length divided by entrance pupil diameter).
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9553 | 0.6824 | 1.55 / 56.1 | element 1, asphere |
| 2 | 7.6732 | 0.1922 | air | asphere |
| 3 | 14.3144 | 0.2621 | 1.67 / 19.2 | element 2, asphere |
| 4 | 4.5063 | 0.3941 | air | asphere |
| 5 | -18.1671 | 0.6095 | 1.57 / 38.0 | element 3, asphere |
| 6 | -4.8702 | 1.0503 | air | asphere |
| 7 | 7.4556 | 0.9383 | 1.55 / 56.1 | element 4, asphere |
| 8 | 6.3977 | 0.3121 | air | asphere |
| 9 | 2.3281 | 0.6 | 1.54 / 55.9 | element 5, asphere |
| 10 | 1.4304 | 0.4238 | air | asphere |
| 11 | infinity | 0.2963 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1902 | 3.4618E-03 | 7.5704E-03 | -2.2391E-02 | 5.3449E-02 | -8.0582E-02 | 7.7534E-02 | -4.6386E-02 | 1.5727E-02 | -2.3279E-03 |
| 2 | 7.1679 | -3.3451E-02 | 2.0143E-02 | -3.1095E-02 | 1.0201E-01 | -2.2594E-01 | 2.9866E-01 | -2.3259E-01 | 9.8296E-02 | -1.7436E-02 |
| 3 | 83.3037 | -6.7433E-02 | 6.963E-02 | -3.7874E-02 | 9.2998E-02 | -2.3865E-01 | 3.3107E-01 | -2.5954E-01 | 1.0976E-01 | -1.9681E-02 |
| 4 | 9.0072 | -4.7252E-02 | 7.9874E-02 | -1.1021E-01 | 3.4493E-01 | -7.3657E-01 | 9.3856E-01 | -7.0468E-01 | 2.9076E-01 | -5.0852E-02 |
| 5 | -97.2583 | -5.7869E-02 | 1.4747E-02 | -6.2824E-02 | 1.7688E-01 | -3.2076E-01 | 3.5798E-01 | -2.3303E-01 | 7.987E-02 | -1.0187E-02 |
| 6 | -4.4769 | -4.6585E-02 | -2.3793E-02 | 8.7556E-02 | -1.9312E-01 | 2.5599E-01 | -2.1021E-01 | 1.0491E-01 | -2.9198E-02 | 3.5016E-03 |
| 7 | -18.9264 | -2.6664E-03 | -2.1202E-02 | 1.7526E-02 | -1.1341E-02 | 4.4899E-03 | -1.1275E-03 | 1.7564E-04 | -1.5004E-05 | 5.2264E-07 |
| 8 | -99 | -7.1122E-03 | 1.3622E-03 | -4.8491E-04 | -2.287E-04 | 1.2399E-04 | -2.3286E-05 | 2.2574E-06 | -1.1497E-07 | 2.4563E-09 |
| 9 | -15.7048 | -1.0236E-01 | 1.7524E-02 | 2.1937E-03 | -1.3187E-03 | 2.387E-04 | -2.36E-05 | 1.3601E-06 | -4.2965E-08 | 5.7627E-10 |
| 10 | -5.4821 | -5.744E-02 | 1.7678E-02 | -4.3918E-03 | 7.6357E-04 | -8.3568E-05 | 5.3734E-06 | -1.8464E-07 | 2.6609E-09 | -2.615E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.03 | mm | 0.0973 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1, 1.567 for 1.57 / 38.0, 1.671 for 1.67 / 19.2 the focal length is 5.036 mm
  and the rays meet; with the printed ones it is 4.942 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
