# Miniature camera lens, 4 elements, 0.92 mm

- lens: US8896939B2/example-21
- source: US8896939B2
- example: Example 21, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.92
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 0.92 mm.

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
| 1 | 18.7262 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 4.5792 | 2.6384 | air |  |
| 3 | -2 | 1.171 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 2.65 | 0.539 | air | asphere |
| 5 | 1.68 | 2.4851 | 1.65181 / 21 | element 3, asphere |
| 6 | 39.3358 | 0.2162 | air | asphere |
| 7 | infinity | 0.2039 | air | stop |
| 8 | -8.8174 | 1.7414 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -0.973 | 1 | air | asphere |
| 10 | infinity | 0.545 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.1505789E-01 | -1.4511250E-02 | -9.7452063E-04 | 3.0748389E-05 | 4.6081578E-05 | 1.4105679E-05 | 1.0719970E-07 |
| 4 | -1 | 8.4767719E-02 | 2.2090459E-02 | -5.2183715E-02 | 2.5112141E-02 | 1.5819636E-02 | 3.4396162E-03 | -9.4712809E-04 |
| 5 | -1 | 1.7141693E-02 | -4.2398354E-02 | 5.7699321E-02 | -1.5364979E-03 | -2.7507788E-03 | -6.9125294E-04 | -8.3728172E-04 |
| 6 | -1 | -2.0040339E-02 | 1.9516244E-01 | -2.6039368E-01 | 1.1993868E-02 | 1.5762977E-01 | 7.1955178E-02 | -1.4658578E-01 |
| 8 | -1 | -1.3205174E-02 | -1.5901156E-01 | -8.9946096E-01 | 4.2675448E+00 | -4.3477198E+00 | -6.9433009E+00 | -4.6934431E-01 |
| 9 | -1 | 2.8503971E-03 | -4.5749659E-02 | 3.7431865E-03 | -1.3917689E-02 | 4.4637734E-02 | 1.1883763E-02 | -2.7874913E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -8.9448001E-07 | -3.1468219E-07 | -7.8531627E-08 | 3.8972730E-09 | 8.0598589E-09 | 2.6623680E-09 | 1.0569440E-09 |
| 4 | -1.3865917E-03 | -8.6785576E-04 | -4.0085574E-04 | -1.2273161E-04 | -2.6170948E-06 | 1.9941785E-05 | 2.9096871E-05 |
| 5 | -2.6920618E-04 | 4.4826388E-04 | 1.7512845E-04 | 3.1125296E-05 | -1.4630616E-05 | -2.1805924E-05 | -1.7264162E-05 |
| 6 | -2.8139278E-01 | -2.8556196E-01 | -9.8724477E-02 | 3.5340907E-01 | 9.4184553E-01 | 9.0811093E-01 | 1.3993434E+00 |
| 8 | 2.9579974E+01 | 3.4896880E+01 | -5.0104688E+01 | -1.1433278E+02 | -7.0980959E+01 | 6.8957894E+01 | 2.2897593E+02 |
| 9 | -3.3350745E-02 | -1.8523820E-02 | 4.0759848E-03 | 1.8035561E-02 | 1.8140838E-02 | 1.0176298E-02 | -7.7865541E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -8.1427107E-11 | -1.0000295E-10 | -2.6007954E-11 | 6.9954425E-12 |
| 4 | 1.8418103E-05 | 6.6543843E-06 | -1.9192956E-06 | -2.7457388E-06 |
| 5 | -1.3312986E-05 | -1.2042790E-05 | -4.5335502E-07 | 4.7778598E-06 |
| 6 | -1.8814458E+00 | -2.2201577E+00 | -5.6756273E+00 | 7.2118691E+00 |
| 8 | 6.2224622E+02 | 1.6957750E+02 | -2.4811476E+03 | 1.5360345E+03 |
| 9 | -9.2731207E-03 | -1.0536430E-02 | -6.2486228E-03 | 9.5654637E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.92 | mm | 0.006 | printed | lens table of Example 21 in text.md |
| f_element1 | focal length of element 1 in air |  | -8.16 | mm | 0.0653 | printed | lens table of Example 21 in text.md |
| f_element2 | focal length of element 2 in air |  | -1.96 | mm | 0.0157 | printed | lens table of Example 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Taken from US9036278B2, which prints the same example, where US8896939B2 has another digit: A8 of
  surface 4 is 3.4396162E-03 (here printed 3.4896162E-03); A11 of surface 5 is 4.4826388E-04 (here
  printed 4.4826338E-04). The other examples of both patents show that these are printing faults.
