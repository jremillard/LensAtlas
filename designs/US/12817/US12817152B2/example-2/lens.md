# Camera lens, 8 elements, 43.691 mm, f/3.6

- lens: US12817152B2/example-2
- source: US12817152B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 43.691
- f_number: 3.6
- half_field_deg: 32.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 43.691 mm at f/3.6, with a half field of 32.18
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.68511 | 0.889 | 1.59551 / 39.22 | element 1 |
| 2 | 10.03094 | 4.056 | 1.72916 / 54.68 | element 2 |
| 3 | 38.77968 | 4.561 | air |  |
| 4 | infinity | 4.506 | air | stop |
| 5 | -18.58994 | 0.71 | 1.6398 / 34.47 | element 3 |
| 6 | 29.16481 | 2.456 | 1.6968 / 55.53 | element 4 |
| 7 | -121.45393 | 0.218 | air |  |
| 8 | 263.60213 | 2.927 | 1.85135 / 40.1 | element 5, asphere |
| 9 | -32.94852 | 6.361 | air | asphere |
| 10 | -34.30228 | 5.067 | 1.51633 / 64.06 | element 6, asphere |
| 11 | -35.89308 | 6.207 | air | asphere |
| 12 | -18.21635 | 1.05 | 1.48749 / 70.24 | element 7 |
| 13 | -133.03242 | 0.12 | air |  |
| 14 | -481.05573 | 4.566 | 2.001 / 29.13 | element 8 |
| 15 | -71.23898 | 5.982 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 9.0191175E-08 | 1.3384186E-05 | 2.6197106E-07 | 1.6202076E-07 | 5.2103919E-08 | -3.6078795E-09 | 9.1896159E-10 |
| 9 | 0 | -3.4761958E-08 | 5.3808203E-05 | -8.1873907E-08 | 1.4928541E-07 | -1.6572746E-08 | 1.9602489E-08 | -9.6243797E-10 |
| 10 | 0 | 2.0487431E-07 | -3.1981259E-05 | 2.1531066E-07 | -1.0676284E-08 | 1.4290445E-08 | 2.0450691E-10 | 5.4223681E-12 |
| 11 | 0 | 1.5403208E-07 | -4.4877996E-05 | 1.5337084E-07 | -9.5592594E-08 | 1.0371178E-08 | -1.0856993E-09 | 5.9046063E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | -7.9960662E-11 | -1.1878563E-11 | 7.7395673E-13 | -3.7480737E-14 | 9.9227095E-15 | -1.188171E-15 | 1.7815666E-16 |
| 9 | 3.229772E-11 | -1.5808082E-11 | 4.5059402E-13 | 6.7778093E-14 | -2.0065563E-15 | -5.5390971E-16 | -4.8607073E-17 |
| 10 | 8.1179314E-12 | -1.0337662E-12 | -7.0079471E-15 | 4.2738975E-15 | -6.4829251E-18 | -2.2077658E-17 | 6.3530952E-19 |
| 11 | 2.6910103E-13 | -4.087568E-13 | 2.4595092E-14 | -1.1058284E-15 | 5.5142172E-17 | -1.6718859E-18 | 2.1910776E-19 |

| surface | A17 | A18 | A19 | A20 | A21 | A22 |
|---|---|---|---|---|---|---|
| 8 | -4.2485929E-17 | 5.1379766E-18 | -2.3719193E-19 | -2.3808687E-21 | 5.1083832E-22 | -1.0429335E-23 |
| 9 | 1.5963363E-17 | -7.1714879E-19 | -4.7042432E-20 | 4.1525953E-21 | -2.4966585E-23 | -3.0394304E-24 |
| 10 | 4.3239247E-20 | 3.0387317E-21 | -9.5822216E-22 | 7.0071881E-23 | -2.3111897E-24 | 3.0012473E-26 |
| 11 | -3.8473854E-20 | 2.3366115E-21 | -1.5771057E-23 | -3.8507583E-24 | 1.5307614E-25 | -1.8174918E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43.691 | mm | 0.175 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.982 | mm | 0.0239 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
