# Camera lens, 8 elements, 10.22 mm

- lens: US11947187B2/example-1
- source: US11947187B2
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.22
- f_number: not given
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens assembly". It
has 8 elements and 16 aspheric surfaces. The focal length is 10.22 mm, with a half field of 36.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.3082 | air | 0 in the patent, stop |
| 2 | 3.0182 | 1.42 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 15.9114 | 0.054 | air | 2 in the patent, asphere |
| 4 | 17.917 | 0.331 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 6.1452 | 0.3917 | air | 4 in the patent, asphere |
| 6 | 10.7975 | 0.4319 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 11.0834 | 0.5246 | air | 6 in the patent, asphere |
| 8 | 27.0411 | 0.33 | 1.57 / 37.4 | 7 in the patent, element 4, asphere |
| 9 | 17.5492 | 0.1302 | air | 8 in the patent, asphere |
| 10 | 30.6838 | 0.4696 | 1.68 / 19.2 | 9 in the patent, element 5, asphere |
| 11 | 67.1011 | 0.9511 | air | 10 in the patent, asphere |
| 12 | 76.4143 | 0.4262 | 1.57 / 37.4 | 11 in the patent, element 6, asphere |
| 13 | -73.7919 | 0.8733 | air | 12 in the patent, asphere |
| 14 | 8.5876 | 0.501 | 1.55 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 18.7412 | 1.1727 | air | 14 in the patent, asphere |
| 16 | -4.4301 | 0.4 | 1.54 / 55.9 | 15 in the patent, element 8, asphere |
| 17 | 124.1378 | 0.5696 | air | 16 in the patent, asphere |
| 18 | infinity | 0.2184 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.9617 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0423 | 4.5851E-05 | -2.394E-04 | 1.0718E-04 | 2.1059E-06 | -2.4747E-05 | 1.0727E-05 | -2.2287E-06 |
| 3 | 2.6911 | -7.1609E-03 | 8.7354E-03 | -5.3334E-03 | 2.0314E-03 | -4.3079E-04 | 3.8408E-05 | 1.618E-06 |
| 4 | 13.4737 | -5.9149E-03 | 1.0199E-02 | -5.7476E-03 | 2.0222E-03 | -3.3646E-04 | -1.0519E-06 | 8.7948E-06 |
| 5 | 1.4079 | -8.0161E-04 | 7.0357E-03 | -6.1145E-03 | 5.1763E-03 | -2.9542E-03 | 1.1308E-03 | -2.6771E-04 |
| 6 | 16.3763 | -8.3568E-03 | 2.2012E-03 | 4.5865E-04 | -1.4354E-04 | 7.4976E-05 | -9.4815E-06 | -1.1703E-06 |
| 7 | 12.7272 | -8.3243E-03 | 1.5411E-03 | 1.2867E-03 | -1.5005E-03 | 1.3461E-03 | -6.9279E-04 | 2.0727E-04 |
| 8 | 48.1304 | -1.4189E-02 | 1.3846E-03 | -6.7206E-03 | 7.2887E-03 | -4.6742E-03 | 1.9294E-03 | -4.9322E-04 |
| 9 | 49.6997 | -2.2923E-02 | 1.0518E-02 | -1.2064E-02 | 7.7197E-03 | -3.5437E-03 | 1.206E-03 | -2.721E-04 |
| 10 | 35.4482 | -2.8914E-02 | 1.1669E-02 | -6.6877E-03 | 2.4884E-03 | -8.5224E-04 | 3.1231E-04 | -8.2011E-05 |
| 11 | 8.4467 | -2.4003E-02 | 6.7075E-03 | -3.4372E-03 | 1.4659E-03 | -5.1853E-04 | 1.3654E-04 | -2.3892E-05 |
| 12 | -99 | -2.0231E-02 | -1.8305E-03 | 2.2508E-03 | -1.0486E-03 | 2.4225E-04 | -2.71E-05 | 7.8963E-07 |
| 13 | -99 | -1.9212E-02 | -1.8536E-03 | 2.5297E-03 | -1.0207E-03 | 2.3317E-04 | -3.115E-05 | 2.4265E-06 |
| 14 | 1.3461 | -5.8686E-03 | -9.4358E-03 | 2.7931E-03 | -4.9543E-04 | 5.7144E-05 | -4.0782E-06 | 1.727E-07 |
| 15 | 14.239 | 6.8523E-03 | -1.0919E-02 | 2.9728E-03 | -5.0651E-04 | 5.8223E-05 | -4.3646E-06 | 2.0164E-07 |
| 16 | -1.1934 | -6.5086E-03 | 1.108E-03 | -1.5617E-05 | -5.9799E-06 | 5.5865E-07 | -2.4835E-08 | 6.2847E-10 |
| 17 | -97.9123 | -1.5155E-02 | 2.5231E-03 | -2.5834E-04 | 1.6903E-05 | -7.2945E-07 | 2.0869E-08 | -3.8521E-10 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.3669E-07 | -1.0842E-08 |
| 3 | -5.5936E-07 | 2.924E-08 |
| 4 | -1.1437E-06 | 4.5665E-08 |
| 5 | 3.4983E-05 | -1.9183E-06 |
| 6 | 7.8642E-08 | 3.4133E-08 |
| 7 | -3.3568E-05 | 2.289E-06 |
| 8 | 7.0424E-05 | -4.312E-06 |
| 9 | 3.4536E-05 | -1.8541E-06 |
| 10 | 1.1144E-05 | -5.8701E-07 |
| 11 | 2.3545E-06 | -9.5191E-08 |
| 12 | 9.3664E-08 | -5.7884E-09 |
| 13 | -1.0289E-07 | 1.8472E-09 |
| 14 | -4.0203E-09 | 4.0594E-11 |
| 15 | -5.1817E-09 | 5.6485E-11 |
| 16 | -8.7141E-12 | 5.1575E-14 |
| 17 | 4.1739E-12 | -2.0027E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.22 | mm | 0.23 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 10.05 mm and the patent prints 10.22. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
