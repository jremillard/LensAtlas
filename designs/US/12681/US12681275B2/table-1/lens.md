# Wide-angle lens, 6 elements, 2.969 mm, f/2.4

- lens: US12681275B2/table-1
- source: US12681275B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.969
- f_number: 2.4
- half_field_deg: 75.31
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 10 aspheric surfaces. The focal length is 2.969 mm at f/2.4, with a half field of 75.31
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.611 behind surface 1, as printed in the patent.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 75.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.924 | 0.639 | 1.6936 / 49.23 | element 1 |
| 2 | 2.369 | 2.509 | air |  |
| 3 | -2.108 | 0.683 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -6.376 | 0.09 | air | asphere |
| 5 | 5.335 | 1.037 | 1.8017 / 40.63 | element 3, asphere |
| 6 | -6.838 | 1.271 | air | asphere |
| 7 | 5.691 | 1.913 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.386 | 0.149 | air | asphere |
| 9 | -3.012 | 0.791 | 1.6700 / 19.39 | element 5, asphere |
| 10 | 40.802 | 2.129 | air | asphere |
| 11 | 4.303 | 2.087 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 17.911 | 0.457 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.756 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -2.45744 | 1.4239E-02 | -1.0952E-02 | 5.4679E-03 | -1.401E-03 | 1.3811E-04 | 3.3579E-05 | -1.4825E-05 | 2.2472E-06 | -1.2875E-07 |
| 4 | -97.4434 | 4.4295E-02 | -8.464E-02 | 9.1301E-02 | -6.4061E-02 | 3.1159E-02 | -1.0234E-02 | 2.1603E-03 | -2.6511E-04 | 1.4433E-05 |
| 5 | -2.77369 | 5.1139E-02 | -8.3074E-02 | 9.3043E-02 | -7.1574E-02 | 3.815E-02 | -1.3631E-02 | 3.1061E-03 | -4.0806E-04 | 2.3526E-05 |
| 6 | -16.3076 | 1.0108E-02 | -4.6551E-03 | 4.0006E-03 | -4.819E-03 | 4.4934E-03 | -2.6138E-03 | 9.2651E-04 | -1.8421E-04 | 1.562E-05 |
| 7 | -6.997 | 1.7713E-02 | -5.0541E-03 | -2.8593E-03 | 5.7255E-03 | -5.4222E-03 | 2.5185E-03 | -5.7394E-04 | 3.6162E-05 | 4.7123E-06 |
| 8 | -4.6714 | -1.2726E-01 | 1.7761E-01 | -1.7948E-01 | 1.2059E-01 | -5.4555E-02 | 1.6127E-02 | -2.9326E-03 | 2.9008E-04 | -1.1392E-05 |
| 9 | 0.176961 | -1.6311E-01 | 2.3127E-01 | -2.2427E-01 | 1.5612E-01 | -7.5072E-02 | 2.4238E-02 | -4.9863E-03 | 5.8894E-04 | -3.0336E-05 |
| 10 | -87.841 | -7.6566E-02 | 7.0224E-02 | -4.8714E-02 | 2.6996E-02 | -1.0577E-02 | 2.8111E-03 | -4.807E-04 | 4.7603E-05 | -2.075E-06 |
| 11 | -3.75929 | -1.2394E-02 | 3.134E-03 | -9.0663E-04 | 2.0577E-04 | -3.0297E-05 | 2.8244E-06 | -1.6137E-07 | 5.151E-09 | -7.0365E-11 |
| 12 | 7.60413 | -1.2651E-02 | 3.3855E-03 | -1.1179E-03 | 2.3603E-04 | -3.0407E-05 | 2.4351E-06 | -1.1859E-07 | 3.2095E-09 | -3.6999E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.969 | mm | 0.0119 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent puts a flat cover glass in front of the lens, 1 mm thick with a space of 0.5 mm behind
  it. It is left out here; for an object at infinity it changes nothing but the size of the front.
