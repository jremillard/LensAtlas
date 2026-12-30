# Miniature camera lens, 4 elements, 0.9 mm

- lens: US8896939B2/example-22
- source: US8896939B2
- example: Example 22, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 0.9 mm.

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
| 1 | 17.0995 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 4.1771 | 2.7961 | air |  |
| 3 | -1.9501 | 1.1513 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 2.65 | 0.5376 | air | asphere |
| 5 | 1.5034 | 2.3741 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 14.7189 | 0.2204 | air | asphere |
| 7 | infinity | 0.2039 | air | stop |
| 8 | -9.5 | 1.7312 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -0.9537 | 1.2 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.3453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.1763294E-01 | -1.4649613E-02 | -1.0142573E-03 | 2.2815450E-05 | 4.4275237E-05 | 1.3675267E-05 | 1.8785587E-08 |
| 4 | -1 | 8.7697195E-02 | 2.1605446E-02 | -5.0795706E-02 | 2.5253558E-02 | 1.5533022E-02 | 3.1772980E-03 | -1.1021086E-03 |
| 5 | -1 | 1.7277918E-02 | -3.4285689E-02 | 5.6053486E-02 | -1.6910907E-03 | -2.3359968E-03 | -3.3673201E-04 | -6.3717181E-04 |
| 6 | -1 | -2.0140004E-02 | 2.1593002E-01 | -2.2540522E-01 | 2.8644979E-02 | 1.4729528E-01 | 4.3805665E-02 | -1.7703270E-01 |
| 8 | -1 | -7.8637476E-03 | -1.6402903E-01 | -8.8690702E-01 | 4.2876137E+00 | -4.3470074E+00 | -6.9749508E+00 | -5.2010918E-01 |
| 9 | -1 | 5.8924992E-04 | -3.1525739E-02 | -1.2377806E-02 | -1.7926325E-02 | 4.8345612E-02 | 1.6308376E-02 | -2.5558145E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -9.0528186E-07 | -3.1275375E-07 | -7.6537364E-08 | 4.8005891E-09 | 8.3713816E-09 | 2.7502494E-09 | 1.0763121E-09 |
| 4 | -1.4614586E-03 | -8.9878536E-04 | -4.1132146E-04 | -1.2488889E-04 | -1.9762694E-06 | 2.1168740E-05 | 3.0159245E-05 |
| 5 | -1.7307424E-04 | 4.9143460E-04 | 1.9384389E-04 | 3.8604406E-05 | -1.2498711E-05 | -2.2203009E-05 | -1.8630062E-05 |
| 6 | -3.0011137E-01 | -2.8394017E-01 | -7.2610255E-02 | 3.9329276E-01 | 9.9964059E-01 | 9.4461729E-01 | 1.3910286E+00 |
| 8 | 2.9550238E+01 | 3.4948506E+01 | -4.9906845E+01 | -1.1395213E+02 | -7.0467525E+01 | 6.9366728E+01 | 2.2876582E+02 |
| 9 | -3.3186245E-02 | -1.9578900E-02 | 2.7265117E-03 | 1.6972712E-02 | 1.7588972E-02 | 1.0110658E-02 | -5.1767679E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -7.9126860E-11 | -1.0071252E-10 | -2.6710039E-11 | 6.6275647E-12 |
| 4 | 1.9152211E-05 | 7.0961174E-06 | -1.6853458E-06 | -2.6424498E-06 |
| 5 | -1.4742738E-05 | -1.3052760E-05 | -8.6621935E-07 | 4.9454311E-06 |
| 6 | -1.9645452E+00 | -2.3634996E+00 | -5.8106754E+00 | 7.2901217E+00 |
| 8 | 6.2060246E+02 | 1.6586757E+02 | -2.4852945E+03 | 1.5421757E+03 |
| 9 | -8.8864657E-03 | -1.0211333E-02 | -6.1289279E-03 | 9.3869821E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9 | mm | 0.051 | printed | lens table of Example 22 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.47 | mm | 0.0598 | printed | lens table of Example 22 in text.md |
| f_element2 | focal length of element 2 in air |  | -1.94 | mm | 0.0155 | printed | lens table of Example 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
