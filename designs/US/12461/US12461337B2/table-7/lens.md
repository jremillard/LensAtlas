# Wide-angle lens, 5 elements, 2.75 mm, f/2

- lens: US12461337B2/table-7
- source: US12461337B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2
- half_field_deg: 53.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.75 mm at f/2, with a half field of
53.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 53.6 degrees.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1836 | 0.3363 | 1.64 / 20.4 | element 1, asphere |
| 2 | 2.0324 | 0.735 | air | asphere |
| 3 | infinity | 0.1944 | air | stop |
| 4 | -18.8553 | 0.8057 | 1.76 / 49.6 | element 2, asphere |
| 5 | -1.9106 | 0.132 | air | asphere |
| 6 | -2.8769 | 0.3893 | 1.64 / 20.4 | element 3, asphere |
| 7 | -4.7977 | 0.7381 | air | asphere |
| 8 | -1.7902 | 0.3487 | 1.64 / 20.4 | element 4, asphere |
| 9 | -1.0639 | 0.4668 | air | asphere |
| 10 | 3.6914 | 0.663 | 1.64 / 20.4 | element 5, asphere |
| 11 | 1.5788 | 0.7757 | air | asphere |
| 12 | infinity | 0.21 | 1.51 / 64.2 | filter or cover glass |
| 13 | infinity | 0.462423 | air |  |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -14.8019 | 5.6867E-02 | -4.8725E-02 | 3.7887E-02 | -4.0206E-02 | 2.4493E-02 | -9.3663E-03 | 1.6532E-03 | 0 | 0 |
| 2 | -5.9983 | 9.0894E-02 | -7.5991E-02 | 4.7203E-02 | -7.7765E-02 | 1.1157E-02 | 2.5709E-02 | -8.4275E-03 | 0 | 0 |
| 4 | 0 | -5.8643E-02 | -5.387E-01 | 5.041E+00 | -3.1791E+01 | 1.2069E+02 | -2.8184E+02 | 3.9414E+02 | -3.0319E+02 | 9.8841E+01 |
| 5 | 0.8622 | 8.6286E-02 | -3.1475E-01 | 8.9024E-01 | -1.753E+00 | 2.176E+00 | -1.7859E+00 | 9.7462E-01 | -3.2762E-01 | 5.3654E-02 |
| 6 | -38.6078 | -4.8985E-02 | -1.0092E-01 | 5.4438E-01 | -9.1463E-01 | 7.0408E-01 | -2.3933E-01 | 9.1612E-03 | 1.5037E-02 | -2.8898E-03 |
| 7 | 7.368 | 1.1404E-02 | -1.3815E-01 | 2.1101E-01 | -3.2173E-02 | -2.8202E-01 | 3.4896E-01 | -1.9033E-01 | 5.1722E-02 | -5.7002E-03 |
| 8 | 0.2978 | 1.3997E-01 | 3.3553E-02 | -5.7677E-01 | 1.0831E+00 | -9.0663E-01 | 3.7595E-01 | -6.463E-02 | -1.2813E-03 | 1.193E-03 |
| 9 | -3.9516 | -5.567E-02 | 1.4506E-01 | -4.0305E-01 | 4.1008E-01 | -4.4737E-02 | -1.9E-01 | 1.3868E-01 | -3.9282E-02 | 4.0848E-03 |
| 10 | -1.6748 | 1.9505E-01 | -3.7692E-01 | 3.5142E-01 | -2.0328E-01 | 7.4347E-02 | -1.6522E-02 | 1.9398E-03 | -6.472E-05 | -4.86E-06 |
| 11 | -0.5875 | -9.1598E-03 | -1.679E-01 | 1.8161E-01 | -1.1083E-01 | 4.2621E-02 | -1.0505E-02 | 1.6011E-03 | -1.3664E-04 | 4.9601E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.0186 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 53.6 deg | 2.5 | mm | 0.05 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.605 for the last distance. There the rays do not meet: they come together
  0.4624 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (2.737 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12.
