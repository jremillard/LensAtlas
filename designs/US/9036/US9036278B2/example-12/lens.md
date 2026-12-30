# Miniature camera lens, 4 elements, 0.81 mm

- lens: US9036278B2/example-12
- source: US9036278B2
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.81
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging device".
It has 4 elements and 6 aspheric surfaces. The focal length is 0.81 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints KA = 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.1441 | 1.25 | 1.755 / 52.3 | element 1 |
| 2 | 5.1291 | 2.6558 | air |  |
| 3 | -2.086 | 1.1665 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 2.0476 | 0.5611 | air | asphere |
| 5 | 1.6043 | 2.5527 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 31.4099 | 0.2897 | air | asphere |
| 7 | infinity | 0.2039 | air | stop |
| 8 | -14.5885 | 1.7468 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -0.8756 | 1 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.3712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.0572994E-01 | -1.4511614E-02 | -8.2275486E-04 | 7.4822961E-05 | 5.5450015E-05 | 1.5512504E-05 | 1.3820089E-07 |
| 4 | -1 | 1.4746897E-02 | 6.1707903E-02 | -5.5613020E-02 | 2.3650277E-02 | 1.6138478E-02 | 3.9570260E-03 | -6.3677421E-04 |
| 5 | -1 | 2.8618006E-03 | -4.1290899E-02 | 6.8938755E-02 | 5.9760074E-04 | -3.4264438E-03 | -1.5076591E-03 | -1.2826369E-03 |
| 6 | -1 | -4.4508168E-02 | 2.9566950E-01 | -2.8515491E-01 | -7.4221962E-02 | 1.4897478E-01 | 1.9538288E-01 | 6.1023606E-02 |
| 8 | -1 | -3.4147945E-02 | -1.5052747E-01 | -8.0961634E-01 | 4.2801406E+00 | -4.5455910E+00 | -7.3738606E+00 | -9.3612011E-01 |
| 9 | -1 | 1.8753326E-02 | -4.0177622E-02 | 1.0994458E-02 | -1.9886408E-02 | 3.6483657E-02 | 7.0061266E-03 | -2.8268371E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -9.7377135E-07 | -3.5463414E-07 | -9.1751302E-08 | 4.7787754E-10 | 7.3833996E-09 | 2.5888323E-09 | 1.0725811E-09 |
| 4 | -1.2622915E-03 | -8.4163596E-04 | -4.0984068E-04 | -1.3854081E-04 | -1.5190011E-05 | 1.2374085E-05 | 2.5380425E-05 |
| 5 | -4.1414825E-04 | 4.6178060E-04 | 2.3122477E-04 | 7.8202345E-05 | 1.8038899E-05 | -3.4388779E-06 | -8.8918236E-06 |
| 6 | -1.1435025E-01 | -3.0190663E-01 | -3.9962356E-01 | -2.5158341E-01 | 2.7264327E-01 | 2.9335206E-01 | 1.5002750E+00 |
| 8 | 2.9529630E+01 | 3.6131899E+01 | -4.6592381E+01 | -1.0793290E+02 | -6.2966743E+01 | 7.2629892E+01 | 2.1324787E+02 |
| 9 | -3.1403816E-02 | -1.5612323E-02 | 6.5931647E-03 | 1.9740956E-02 | 1.8336090E-02 | 9.5611467E-03 | -2.1092848E-03 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -7.1090664E-11 | -9.5337422E-11 | -2.4643085E-11 | 7.2288237E-12 |
| 4 | 1.7099305E-05 | 6.6488224E-06 | -1.3937471E-06 | -2.0530833E-06 |
| 5 | -1.0600309E-05 | -1.2048219E-05 | -1.4939586E-06 | 3.4885641E-06 |
| 6 | -3.3700777E-01 | 9.1608180E-01 | -3.1046149E+00 | 1.2060746E+00 |
| 8 | 5.6316318E+02 | 5.0871344E+01 | -2.5818436E+03 | 1.9324258E+03 |
| 9 | -1.0625880E-02 | -1.1410705E-02 | -6.2574343E-03 | 1.0712433E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.81 | mm | 0.006 | printed | lens table of Example 12 in text.md |
| f_element1 | focal length of element 1 in air |  | -9.88 | mm | 0.079 | printed | lens table of Example 12 in text.md |
| f_element2 | focal length of element 2 in air |  | -1.76 | mm | 0.0141 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
