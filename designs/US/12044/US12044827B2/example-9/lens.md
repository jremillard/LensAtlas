# Miniature camera lens, 6 elements, 6.25 mm, f/1.95

- lens: US12044827B2/example-9
- source: US12044827B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.25
- f_number: 1.95
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.25 mm at f/1.95, with a
half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7532 behind surface 1, as printed in the patent.
- F-number 1.95 (focal length divided by entrance pupil diameter).
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9581 | 1.1479 | 1.55 / 56.1 | element 1, asphere |
| 2 | -49.2280 | 0.0296 | air | asphere |
| 3 | 40.8658 | 0.33 | 1.68 / 19.2 | element 2, asphere |
| 4 | 89.0986 | 0.1459 | air | asphere |
| 5 | infinity | 0.048 | air |  |
| 6 | -7.3508 | 0.279 | 1.55 / 56.1 | element 3, asphere |
| 7 | 5.0831 | 0.4122 | air | asphere |
| 8 | 5.8133 | 0.3368 | 1.68 / 19.2 | element 4, asphere |
| 9 | 6.0957 | 0.9937 | air | asphere |
| 10 | 11.4585 | 0.279 | 1.55 / 56.1 | element 5, asphere |
| 11 | 3.3779 | 0.4551 | air | asphere |
| 12 | 7.5801 | 0.5487 | 1.68 / 19.2 | element 6, asphere |
| 13 | 6.6515 | 0.2756 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.702 | 6.0097E-02 | -3.0927E-02 | 5.2066E-02 | -7.2993E-02 | 6.7871E-02 | -3.9784E-02 | 1.4149E-02 | -2.7857E-03 | 2.3183E-04 |
| 2 | 50 | -3.9095E-01 | 1.2237E+00 | -2.1611E+00 | 2.53E+00 | -1.9999E+00 | 1.0493E+00 | -3.4845E-01 | 6.5939E-02 | -5.3865E-03 |
| 3 | -79.0953 | -3.6966E-01 | 1.1497E+00 | -2.08E+00 | 2.4856E+00 | -2.0107E+00 | 1.0861E+00 | -3.7368E-01 | 7.3688E-02 | -6.3063E-03 |
| 4 | 38.233 | 6.6997E-02 | 6.0548E-02 | -4.0918E-01 | 7.4223E-01 | -7.8387E-01 | 5.3988E-01 | -2.3893E-01 | 6.109E-02 | -6.7874E-03 |
| 6 | -81.17 | 4.056E-01 | -6.9837E-01 | 9.1809E-01 | -8.8144E-01 | 6.1853E-01 | -2.5452E-01 | 2.8193E-02 | 1.7201E-02 | -4.9736E-03 |
| 7 | -99 | 3.4703E-01 | -6.8601E-01 | 7.7796E-01 | 5.6111E-02 | -1.8446E+00 | 3.3041E+00 | -2.9579E+00 | 1.3946E+00 | -2.7762E-01 |
| 8 | 23.3924 | -9.5276E-02 | -1.5515E-01 | 2.3925E-01 | -2.1783E-01 | -1.7833E-01 | 9.2196E-01 | -1.2219E+00 | 7.3792E-01 | -1.7796E-01 |
| 9 | 20.6408 | -5.7206E-02 | -7.3355E-02 | 1.5512E-01 | -2.1878E-01 | 3.1253E-01 | -3.0404E-01 | 1.9069E-01 | -7.2496E-02 | 1.2447E-02 |
| 10 | 8.6488 | -8.236E-02 | -8.9327E-03 | 3.6929E-03 | 6.7067E-03 | -1.4837E-02 | 1.5838E-02 | -8.29E-03 | 2.1014E-03 | -2.0709E-04 |
| 11 | -3.4163 | -9.6084E-02 | 4.559E-02 | -5.3587E-02 | 4.7084E-02 | -3.0466E-02 | 1.3198E-02 | -3.5121E-03 | 5.1221E-04 | -3.0743E-05 |
| 12 | -21.7056 | -1.0558E-01 | 6.2523E-02 | -3.6152E-02 | 1.6078E-02 | -5.6877E-03 | 8.0739E-04 | 1.7939E-04 | -6.8549E-05 | 5.7542E-06 |
| 13 | -77.6851 | -8.6315E-02 | 3.1789E-02 | -1.392E-02 | 5.0492E-03 | -1.5081E-03 | 2.8439E-04 | -2.6163E-05 | 6.7573E-07 | 3.6387E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.25 | mm | 0.0917 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.678 for 1.68 / 19.2 the focal length is 6.249 mm and the rays meet; with the printed ones it is
  6.167 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rays in the inner 85 percent of the aperture meet within 3.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
