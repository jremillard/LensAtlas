# Camera lens, 5 elements, 17.35 mm

- lens: US12032137B2/table-7
- source: US12032137B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.35
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 17.35 mm, with a half field of 14.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7377 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 14.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8327 | 1.6 | 1.54 / 56.1 | element 1, asphere |
| 2 | -35.3776 | 0.06 | air | asphere |
| 3 | 28.4935 | 0.468 | 1.65 / 23.5 | element 2, asphere |
| 4 | 3.6821 | 1.444 | air | asphere |
| 5 | 6.4406 | 0.892 | 1.68 / 19.2 | element 3, asphere |
| 6 | 64.3339 | 0.599 | air | asphere |
| 7 | 21.5204 | 0.9293 | 1.62 / 25.9 | element 4, asphere |
| 8 | 5.6401 | 1.4743 | air | asphere |
| 9 | 13.7287 | 0.4731 | 1.54 / 56.1 | element 5, asphere |
| 10 | 10.0567 | 5.7775 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 1.2906 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.4866 | 3.4195E-03 | -6.1979E-05 | 3.1983E-05 | -4.4732E-06 | -1.7555E-06 | 7.8515E-07 | -1.4105E-07 | 1.0593E-08 | -2.766E-10 |
| 2 | 99 | -3.3463E-03 | 5.0214E-03 | -2.3548E-03 | 7.3268E-04 | -1.7054E-04 | 2.6625E-05 | -2.4944E-06 | 1.2474E-07 | -2.5459E-09 |
| 3 | 1.8619 | -2.6041E-02 | 1.3543E-02 | -4.7088E-03 | 1.1907E-03 | -2.2222E-04 | 2.8861E-05 | -2.3368E-06 | 1.0262E-07 | -1.8379E-09 |
| 4 | -1.5931 | -2.5731E-02 | 1.1432E-02 | -3.6804E-03 | 9.627E-04 | -1.9817E-04 | 3.2602E-05 | -3.8534E-06 | 2.4729E-07 | -4.7979E-09 |
| 5 | -8.4648 | -3.396E-03 | 1.0224E-03 | -2.8577E-04 | -3.0759E-05 | 1.9471E-05 | -3.6521E-06 | 6.6124E-07 | -1.3768E-07 | 1.1644E-08 |
| 6 | 9.0497 | -1.312E-02 | 5.1281E-03 | -1.5641E-03 | -8.4593E-05 | 1.819E-04 | -5.9026E-05 | 1.0392E-05 | -1.0542E-06 | 4.8452E-08 |
| 7 | 99 | -2.2762E-02 | 1.093E-02 | -2.6058E-03 | -8.6804E-04 | 8.6166E-04 | -3.1513E-04 | 6.6006E-05 | -7.7156E-06 | 3.8155E-07 |
| 8 | 1.779 | -1.8663E-02 | 1.1317E-02 | -2.9246E-03 | -3.4314E-04 | 7.9652E-04 | -3.9872E-04 | 1.1123E-04 | -1.6704E-05 | 1.0432E-06 |
| 9 | -99 | -3.8667E-02 | 5.3032E-03 | 1.1052E-03 | -1.2833E-03 | 6.5733E-04 | -2.1272E-04 | 4.4802E-05 | -5.3336E-06 | 2.6574E-07 |
| 10 | -56.9922 | -3.2277E-02 | 5.1415E-03 | -1.7383E-04 | -3.4212E-04 | 1.7335E-04 | -4.8077E-05 | 8.5477E-06 | -8.766E-07 | 4.0231E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.35 | mm | 0.515 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.615 for 1.62 / 25.9, 1.678 for 1.68 / 19.2 the focal length is 17.34 mm and the rays meet; with
  the printed ones it is 17.84 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
