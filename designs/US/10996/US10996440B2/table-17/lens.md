# Miniature camera lens, 6 elements, 3.89 mm, f/1.75

- lens: US10996440B2/table-17
- source: US10996440B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 1.75
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.89 mm at f/1.75, with a half field
of 37.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4215 behind surface 1, as printed in the patent.
- F-number 1.75 (focal length divided by entrance pupil diameter).
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5189 | 0.7033 | 1.55 / 56.1 | element 1, asphere |
| 2 | 8.8533 | 0.0902 | air | asphere |
| 3 | 17.3896 | 0.2615 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.2606 | 0.3723 | air | asphere |
| 5 | 17.2337 | 0.3866 | 1.55 / 56.1 | element 3, asphere |
| 6 | 19.7788 | 0.352 | air | asphere |
| 7 | -12.2956 | 0.5654 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.6084 | 0.0489 | air | asphere |
| 9 | -20.6867 | 0.4193 | 1.65 / 23.5 | element 5, asphere |
| 10 | -2814.2864 | 0.1853 | air | asphere |
| 11 | -4.3705 | 0.33 | 1.54 / 55.9 | element 6, asphere |
| 12 | 2.3402 | 0.2714 | air | asphere |
| 13 | infinity | 0.4267 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.2162 | 7.6097E-02 | -4.1288E-03 | 1.1765E-02 | -4.0024E-02 | 5.5975E-02 | -4.0403E-02 | 7.1401E-03 |
| 2 | -10.665 | -1.2097E-01 | 1.6125E-01 | -1.9077E-01 | 2.314E-01 | -2.7208E-01 | 1.8039E-01 | -4.8164E-02 |
| 3 | -24.8576 | -1.6484E-01 | 3.367E-01 | -3.0438E-01 | 2.7217E-01 | -3.0092E-01 | 2.5561E-01 | -8.4041E-02 |
| 4 | -39.9774 | -1.5744E-02 | 2.1635E-01 | -1.6109E-01 | 7.4905E-02 | 1.4008E-01 | -2.6768E-01 | 2.0708E-01 |
| 5 | -1.7 | -1.8697E-01 | 4.0187E-02 | -1.3563E-01 | 3.1726E-01 | -4.0679E-01 | 2.4225E-01 | 3.8795E-03 |
| 6 | -64.2853 | -1.5224E-01 | 2.3732E-02 | -1.5605E-01 | 2.6391E-01 | -2.0808E-01 | 8.4998E-02 | -6.3458E-03 |
| 7 | -69.9 | 1.641E-02 | 5.8831E-03 | -1.0767E-01 | 9.9776E-02 | -4.3953E-02 | 9.7151E-03 | -8.4653E-04 |
| 8 | -5.9319 | 1.138E-02 | 1.4236E-02 | 6.5955E-03 | -1.1463E-02 | 3.9781E-03 | -5.6013E-04 | 2.8756E-05 |
| 9 | -1.7 | -4.1037E-02 | -4.4802E-02 | 6.5451E-02 | -3.8033E-02 | 1.1575E-02 | -1.7612E-03 | 1.0546E-04 |
| 10 | -1.7 | -7.5611E-02 | 1.4226E-02 | 6.9872E-03 | -5.8613E-03 | 1.8769E-03 | -2.7995E-04 | 1.5725E-05 |
| 11 | -2.04 | -6.769E-02 | 1.3466E-02 | 1.5191E-02 | -8.1489E-03 | 1.7335E-03 | -1.7544E-04 | 6.8763E-06 |
| 12 | -8.8101 | -8.0559E-02 | 3.9931E-02 | -1.4768E-02 | 3.6056E-03 | -5.5786E-04 | 4.7955E-05 | -1.6877E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0427 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 3.896 mm
  and the rays meet; with the printed ones it is 3.854 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
