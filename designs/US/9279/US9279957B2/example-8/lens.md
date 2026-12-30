# Miniature camera lens, 5 elements, 4.39 mm, f/2.9

- lens: US9279957B2/example-8
- source: US9279957B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.9
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.39 mm
at f/2.9, with a half field of 39.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.9 (focal length divided by entrance pupil diameter).
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.56927 | 0.612 | 1.53410 / 55.80 | element 1, asphere |
| 2 | 62.77589 | 0.126 | air | asphere |
| 3 | infinity | 0.063 | air | stop |
| 4 | -6.30119 | 0.354 | 1.63370 / 24.10 | element 2, asphere |
| 5 | 31.24436 | 0.328 | air | asphere |
| 6 | -6.33840 | 0.349 | 1.53372 / 55.82 | element 3, asphere |
| 7 | -7.46913 | 0.463 | air | asphere |
| 8 | -62.84123 | 0.38 | 1.63164 / 21.50 | element 4, asphere |
| 9 | -29.03855 | 0.176 | air | asphere |
| 10 | 2.99641 | 0.938 | 1.53390 / 55.95 | element 5, asphere |
| 11 | 1.62519 | 0.487 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 | filter or cover glass |
| 13 | infinity | 0.484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -20.498259 | -1.2678403E-01 | 7.4463227E+00 | -2.4961395E+01 | -4.7840875E+01 | 5.4833738E+02 | -1.5505225E+03 | 1.6629091E+03 | 7.6876452E+02 | -3.3843753E+03 | 1.7707007E+03 | 1.626997E+03 | -6.0197204E+02 | -2.7643785E+03 | 2.8028209E+03 | -8.1398936E+02 |
| 2 | 2.608637 | -2.7274111E-01 | 2.2441876E+00 | -1.0662053E+01 | 2.4106664E+01 | -1.0102384E+01 | -8.4860045E+01 | 2.5455188E+02 | -4.53055E+02 | 6.7019959E+02 | -6.496453E+02 | -9.648188E+01 | 1.2277909E+03 | -1.5538838E+03 | 8.7454032E+02 | -1.9478922E+02 |
| 4 | -6.0253863 | 1.5158641E-01 | -1.6580576E+00 | 9.683409E+00 | -1.9875368E+01 | -5.3708956E+01 | 3.8494739E+02 | -7.4935411E+02 | 2.2561769E+02 | 5.7142615E+02 | 2.1132168E+03 | -7.8700807E+03 | 7.3789144E+03 | 1.4951146E+03 | -6.2441064E+03 | 2.7849394E+03 |
| 5 | 9.740752 | -1.2937718E-01 | 2.2130863E+00 | -9.691978E+00 | 1.6859111E+01 | 1.1622654E+01 | -7.5229001E+01 | 1.3193842E+01 | 2.2456527E+02 | -6.9246658E+01 | -8.5684519E+02 | 1.3114538E+03 | -7.5231584E+01 | -1.4016346E+03 | 1.2767488E+03 | -3.6879271E+02 |
| 6 | 1.7788659 | 9.1677765E-01 | -9.6947664E+00 | 4.2266864E+01 | -9.5097621E+01 | 7.7581678E+01 | 9.6831074E+01 | -2.0965999E+02 | -8.5394699E+01 | 4.7057506E+02 | -2.2678882E+02 | -3.9177203E+02 | 4.7952635E+02 | -8.8872307E+01 | -1.0613015E+02 | 4.5609491E+01 |
| 7 | 5.9209073 | 1.4597058E+00 | -1.1896778E+01 | 4.0075788E+01 | -6.2048443E+01 | 6.9035575E+00 | 1.17991E+02 | -1.5103559E+02 | 5.2703168E+01 | -5.1746545E+01 | 1.9288276E+02 | -1.915941E+02 | 4.2534695E-01 | 1.1228879E+02 | -7.0736402E+01 | 1.4217356E+01 |
| 8 | -9.3649266 | 1.7195168E+00 | -9.2047912E+00 | 2.5189628E+01 | -3.7190405E+01 | 2.5025731E+01 | 4.8009978E-01 | -6.5439415E+00 | -4.9331564E+00 | 6.1266756E+00 | 3.2017468E+00 | -5.7426214E+00 | 1.5294774E+00 | 8.4828869E-01 | -5.542731E-01 | 8.8823273E-02 |
| 9 | -0.03774258 | 1.1958066E+00 | -3.5480021E+00 | 2.8447742E+00 | 6.6003076E+00 | -1.9749997E+01 | 2.2323831E+01 | -1.2567009E+01 | 2.9805026E+00 | 8.7228059E-02 | -3.4439816E-01 | 6.4828115E-01 | -6.6768225E-01 | 3.2879472E-01 | -7.8924948E-02 | 7.5382746E-03 |
| 10 | -8.4372609 | 5.5822003E-01 | -2.8952257E+00 | 5.3221412E+00 | -5.2991216E+00 | 2.8346627E+00 | -5.9189414E-01 | 1.7428946E-02 | -2.0557568E-01 | 2.2559541E-01 | -8.95565E-02 | 9.5654337E-03 | 3.3868106E-03 | -9.0019404E-04 | -1.5910886E-05 | 1.5942007E-05 |
| 11 | -3.514309 | -1.3376055E-01 | -4.6783336E-02 | 2.5148559E-01 | -2.3239759E-01 | 7.0762172E-02 | -2.4029042E-03 | 3.3980208E-02 | -4.1691366E-02 | 1.4802969E-02 | 1.4547836E-03 | -2.0984112E-03 | 2.5706385E-04 | 1.1960968E-04 | -3.8181629E-05 | 3.22821E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
