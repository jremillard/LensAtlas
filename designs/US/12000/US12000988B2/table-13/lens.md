# Miniature camera lens, 10 elements, 7.49 mm, f/1.8

- lens: US12000988B2/table-13
- source: US12000988B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.49
- f_number: 1.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.49 mm at f/1.8, with a half field of
38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6034 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2631 | 1 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.0128 | 0.1135 | air | asphere |
| 3 | 14.8496 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 17.4235 | 0.0388 | air | asphere |
| 5 | 30.8690 | 0.36 | 1.67 / 20.4 | element 3, asphere |
| 6 | 7.7468 | 0.0723 | air | asphere |
| 7 | 4.0182 | 0.7141 | 1.55 / 56.1 | element 4, asphere |
| 8 | 11.4947 | 0.2866 | air | asphere |
| 9 | 6.9303 | 0.36 | 1.67 / 20.4 | element 5, asphere |
| 10 | 6.1692 | 0.5954 | air | asphere |
| 11 | -6.6552 | 0.3602 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.7206 | 0.04 | air | asphere |
| 13 | -150.0000 | 0.6555 | 1.68 / 19.2 | element 7, asphere |
| 14 | -24.7920 | 0.5406 | air | asphere |
| 15 | -21.2313 | 0.48 | 1.67 / 20.4 | element 8, asphere |
| 16 | -17.0000 | 0.5479 | air | asphere |
| 17 | -4.9619 | 0.56 | 1.62 / 23.5 | element 9, asphere |
| 18 | -7.5600 | 0.3102 | air | asphere |
| 19 | -4.7390 | 0.55 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.3909 | 0.2395 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3854 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4822 | -9.6415E-04 | -7.0863E-04 | -9.9558E-05 | 1.9543E-04 | -2.0148E-04 | 9.2655E-05 | -2.2758E-05 | 2.9443E-06 | -1.5666E-07 |
| 2 | -99 | 7.6803E-03 | -2.2881E-02 | 2.818E-02 | -2.274E-02 | 1.1842E-02 | -3.8689E-03 | 7.5696E-04 | -7.9913E-05 | 3.4372E-06 |
| 3 | -99 | -9.9383E-03 | -1.8812E-02 | 4.6153E-02 | -4.5944E-02 | 2.6921E-02 | -9.7741E-03 | 2.1391E-03 | -2.5665E-04 | 1.2891E-05 |
| 4 | 70.6527 | 9.8144E-03 | -6.0146E-02 | 1.0875E-01 | -1.0695E-01 | 6.4554E-02 | -2.4544E-02 | 5.7245E-03 | -7.446E-04 | 4.1106E-05 |
| 5 | 99 | 3.395E-02 | -7.1172E-02 | 9.2597E-02 | -8.0288E-02 | 4.577E-02 | -1.6727E-02 | 3.7904E-03 | -4.844E-04 | 2.6505E-05 |
| 6 | -49.8694 | 3.1533E-02 | -5.3534E-02 | 4.5775E-02 | -2.5963E-02 | 1.0208E-02 | -2.518E-03 | 3.5198E-04 | -2.4875E-05 | 6.796E-07 |
| 7 | 0.9671 | 3.2362E-03 | -3.0686E-02 | 2.8163E-02 | -1.4815E-02 | 4.4238E-03 | -3.3325E-04 | -1.8839E-04 | 5.4917E-05 | -4.6514E-06 |
| 8 | 33.845 | -1.675E-02 | -1.7687E-04 | -2.7933E-03 | 2.274E-03 | -1.185E-03 | 5.476E-04 | -1.6711E-04 | 3.0652E-05 | -2.794E-06 |
| 9 | -15.8925 | -2.7418E-02 | -5.0788E-04 | -5.5113E-03 | 8.4661E-03 | -5.5912E-03 | 2.5498E-03 | -7.6587E-04 | 1.2952E-04 | -9.4403E-06 |
| 10 | -39.4099 | 2.5563E-03 | -1.043E-02 | 4.6714E-03 | -1.2955E-03 | 1.5835E-03 | -1.0692E-03 | 3.6967E-04 | -6.6718E-05 | 4.946E-06 |
| 11 | -0.661 | 5.4852E-03 | 1.0639E-02 | -2.2621E-03 | -7.8806E-03 | 7.4649E-03 | -3.1301E-03 | 6.9011E-04 | -7.6189E-05 | 3.1752E-06 |
| 12 | 0.3129 | -1.049E-02 | 4.7124E-02 | -3.1968E-02 | 7.0361E-03 | 2.5135E-03 | -1.9483E-03 | 4.9968E-04 | -6.016E-05 | 2.8475E-06 |
| 13 | -99 | -1.8889E-02 | 1.8552E-02 | -1.4481E-02 | 4.485E-03 | -1.3659E-04 | -2.6391E-04 | 7.2328E-05 | -8.1482E-06 | 3.494E-07 |
| 14 | 43.6785 | 1.2913E-03 | -2.3302E-02 | 1.9055E-02 | -1.066E-02 | 3.8399E-03 | -8.7483E-04 | 1.2237E-04 | -9.5228E-06 | 3.1287E-07 |
| 15 | -58.2906 | 9.4989E-03 | -3.6738E-02 | 2.0155E-02 | -7.0578E-03 | 1.5881E-03 | -2.2214E-04 | 1.8609E-05 | -8.5177E-07 | 1.6368E-08 |
| 16 | 25.2741 | 1.7708E-02 | -2.9988E-02 | 1.448E-02 | -3.9496E-03 | 6.7362E-04 | -7.4189E-05 | 5.2453E-06 | -2.209E-07 | 4.2506E-09 |
| 17 | 0.2693 | 1.6611E-02 | -1.3875E-02 | 3.9121E-03 | -1.2824E-04 | -1.8917E-04 | 4.6568E-05 | -4.8901E-06 | 2.4809E-07 | -4.9888E-09 |
| 18 | 1.2378 | 2.2055E-02 | -1.1269E-02 | 2.8313E-03 | -4.2177E-04 | 3.0414E-05 | 1.8157E-07 | -1.8692E-07 | 1.1574E-08 | -2.3152E-10 |
| 19 | -2.1222 | 1.8626E-02 | -8.7096E-03 | 2.0133E-03 | -2.5986E-04 | 2.0791E-05 | -1.0605E-06 | 3.3602E-08 | -6.0234E-10 | 4.6587E-12 |
| 20 | 11.5597 | -3.578E-03 | -1.1662E-03 | 3.2392E-04 | -3.6571E-05 | 2.2089E-06 | -7.1646E-08 | 1.0259E-09 | 1.0066E-12 | -1.3059E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.49 | mm | 0.158 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 7.49 mm and the rays meet; with
  the printed ones it is 7.344 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 4.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
