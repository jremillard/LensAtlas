# Miniature camera lens, 5 elements, 4.855 mm, f/1.88

- lens: US12831099B2/table-9
- source: US12831099B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.855
- f_number: 1.88
- half_field_deg: 38.475
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens comprising first to fifth lenses". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.855 mm at f/1.88, with a half field of 38.475 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.381 behind surface 1, as printed in the patent.
- F-number 1.88 (focal length divided by entrance pupil diameter).
- Half field: 38.475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.249 | 1.04 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 120.452 | 0.049 | air | asphere |
| 3 | 6.189 | 0.245 | 1.6700 / 19.39 | element 2, asphere |
| 4 | 2.879 | 0.64 | air | asphere |
| 5 | 56.452 | 0.719 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -23.910 | 0.494 | air | asphere |
| 7 | -36.110 | 0.993 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.731 | 0.436 | air | asphere |
| 9 | 8.980 | 0.829 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 1.654 | 0.501 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.232 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.032365 | -2.6867E-05 | 3.634E-03 | -7.465E-03 | 8.8017E-03 | -6.1896E-03 | 2.3186E-03 | -3.7654E-04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 9445.4 | -3.8718E-02 | 1.5315E-01 | -3.5579E-01 | 5.9873E-01 | -7.3186E-01 | 6.1577E-01 | -3.3478E-01 | 1.0553E-01 | -1.4689E-02 | 0 | 0 | 0 | 0 | 0 |
| 3 | 4.0586 | -8.0813E-02 | 1.9017E-01 | -3.5785E-01 | 5.2113E-01 | -5.5555E-01 | 4.1274E-01 | -2.0103E-01 | 5.8055E-02 | -7.6532E-03 | 0 | 0 | 0 | 0 | 0 |
| 4 | -2.2152 | -3.7383E-02 | 7.7109E-02 | -8.2097E-02 | 5.8831E-02 | -5.6763E-03 | -2.5187E-02 | 1.9185E-02 | -4.412E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 1811.2 | -4.5939E-02 | 5.1923E-03 | -5.5701E-03 | -8.9183E-02 | 3.09E-01 | -5.2433E-01 | 5.1346E-01 | -2.9525E-01 | 9.2666E-02 | -1.2195E-02 | 0 | 0 | 0 | 0 |
| 6 | 157.58 | -4.2453E-02 | -1.0247E-02 | 2.0986E-02 | -4.5134E-02 | 5.2202E-02 | -3.6956E-02 | 1.5902E-02 | -3.8591E-03 | 4.2074E-04 | -3.7091E-06 | 0 | 0 | 0 | 0 |
| 7 | 164.67 | -2.0933E-02 | -2.4874E-02 | 4.3157E-02 | -7.488E-02 | 8.8252E-02 | -7.179E-02 | 4.057E-02 | -1.5657E-02 | 4.0276E-03 | -6.603E-04 | 6.2458E-05 | -2.5963E-06 | 0 | 0 |
| 8 | -0.068274 | -1.7492E-02 | -3.8826E-02 | 1.2487E-01 | -1.9671E-01 | 1.9628E-01 | -1.3186E-01 | 6.1201E-02 | -1.9759E-02 | 4.4139E-03 | -6.6838E-04 | 6.5471E-05 | -3.7442E-06 | 9.498E-08 | 0 |
| 9 | 4.0792 | -1.4613E-01 | 2.8676E-02 | 1.5485E-02 | -1.6628E-02 | 8.5665E-03 | -2.8797E-03 | 6.6178E-04 | -1.0526E-04 | 1.1527E-05 | -8.4496E-07 | 3.861E-08 | -9.0397E-10 | 2.3071E-12 | 2.3138E-13 |
| 10 | -0.94981 | -1.3522E-01 | 4.67E-02 | -1.1512E-02 | 1.7392E-03 | -1.8968E-04 | 5.9656E-05 | -2.4752E-05 | 6.0725E-06 | -9.1627E-07 | 8.9543E-08 | -5.7222E-09 | 2.3168E-10 | -5.4059E-12 | 5.5456E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.855 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
