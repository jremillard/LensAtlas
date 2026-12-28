# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US12411315B2/embodiment-2
- source: US12411315B2
- example: Embodiment 2, tables 4, 5, 6
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Changzhou Raytech Optronics Co., Ltd., from the patent "Camera optical lens".
It has 8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The
focal length is 1.8 mm at f/1.8, with a half field of 60 degrees toward the corner of the image. The
free form corrects the distortion of the rectangular image, so x, y and the diagonal are different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 1.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.43), (53.67, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.534 | 0.585 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | 7.156 | 0.699 | air | R2 in the patent |
| 3 | even asphere | 1.856 | 0.341 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 2.852 | 0.411 | air | R4 in the patent |
| 5 | sphere | infinity | -0.079 | air | S1 in the patent, stop |
| 6 | even asphere | 2.741 | 0.485 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -13.486 | 0.074 | air | R6 in the patent |
| 8 | even asphere | 469.93 | 0.467 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -2.097 | 0.087 | air | R8 in the patent |
| 10 | even asphere | -7.325 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 7.328 | 0.166 | air | R10 in the patent |
| 12 | even asphere | -5.414 | 0.551 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 8.796 | 0.11 | air | R12 in the patent |
| 14 | even asphere | 3.553 | 0.432 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.034 | 0.04 | air | R14 in the patent |
| 16 | even asphere | 1.601 | 0.449 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | even asphere | 0.675 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.283 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.84639 | 7.9902E-02 | 7.6132E-02 | -3.0516E-01 | 7.1081E-01 | 8.5920E-02 | -3.0219E+00 | 5.4904E+00 |
| 4 | 8.8252 | 1.1805E-01 | -2.0114E-01 | 1.2779E+00 | -3.3283E+00 | 4.7535E+00 | -2.5760E+00 | -4.1313E-01 |
| 6 | -1.037 | 4.9414E-02 | 3.9619E-02 | -7.4779E-02 | 1.7602E-01 | -1.8546E-01 | 0 | 0 |
| 7 | -10 | -1.5176E-01 | -1.2523E-01 | 4.1813E-01 | -6.5941E-01 | 1.0676E+00 | -5.2971E-01 | -2.2791E-01 |
| 8 | -10 | -1.4095E-01 | -2.0156E-01 | 2.7863E-01 | -3.0324E-01 | 1.4372E+00 | -3.0026E+00 | 3.2270E+00 |
| 9 | 1.6323 | -5.4607E-02 | -4.9926E-01 | 1.8066E+00 | -4.9448E+00 | 9.1507E+00 | -1.0116E+01 | 5.7364E+00 |
| 10 | -6.7691 | -2.4130E-01 | -6.1172E-01 | 2.2136E+00 | -5.6503E+00 | 1.0070E+01 | -1.1151E+01 | 6.4707E+00 |
| 11 | 5.3671 | -1.3598E-01 | -2.3766E-01 | 8.2709E-01 | -1.6011E+00 | 2.2737E+00 | -2.0829E+00 | 1.1506E+00 |
| 12 | 8.5805 | -1.1572E-01 | 1.2450E-01 | -5.2484E-02 | -5.7360E-01 | 1.5884E+00 | -1.7373E+00 | 9.5540E-01 |
| 13 | 5.7331 | -2.0521E-01 | -6.2628E-01 | 7.4980E-01 | 5.9374E-01 | -2.2884E+00 | 2.6139E+00 | -1.5614E+00 |
| 14 | 2.6321 | 3.5302E-01 | -7.8180E-01 | 9.0930E-01 | -4.5231E-01 | -3.2862E-01 | 5.9154E-01 | -3.3780E-01 |
| 15 | -0.68345 | 8.4987E-01 | -6.9421E-01 | 8.9527E-01 | -1.2806E+00 | 1.1212E+00 | -5.7465E-01 | 1.7161E-01 |
| 16 | -0.90298 | -2.6012E-01 | -1.7603E-01 | 4.9824E-01 | -4.2819E-01 | 1.9668E-01 | -5.2858E-02 | 8.2421E-03 |
| 17 | -3.9349 | -1.6064E-01 | 8.8155E-02 | -2.3090E-02 | -6.4730E-04 | 2.3163E-03 | -7.2536E-04 | 1.1226E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -4.1906E+00 | 1.1724E+00 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -1.3886E+00 | 0 |
| 9 | -1.1050E+00 | 0 |
| 10 | -1.4169E+00 | 0 |
| 11 | -3.5217E-01 | 4.6102E-02 |
| 12 | -2.5959E-01 | 2.6740E-02 |
| 13 | 4.8978E-01 | -6.3442E-02 |
| 14 | 8.8760E-02 | -9.0187E-03 |
| 15 | -2.7762E-02 | 1.8867E-03 |
| 16 | -6.8086E-04 | 2.2519E-05 |
| 17 | -9.1085E-06 | 3.1084E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -25 | -5.7138 |
| x^4 y^0 | 7.9055E-02 | 2.9250E-01 |
| x^2 y^2 | 1.5833E-01 | 5.8695E-01 |
| x^0 y^4 | 7.9158E-02 | 2.9275E-01 |
| x^6 y^0 | -4.1266E-02 | -3.1533E-01 |
| x^4 y^2 | -1.2412E-01 | -9.5176E-01 |
| x^2 y^4 | -1.2398E-01 | -9.5121E-01 |
| x^0 y^6 | -4.1420E-02 | -3.1559E-01 |
| x^8 y^0 | 1.7047E-02 | 4.6261E-01 |
| x^6 y^2 | 6.8320E-02 | 1.8566E+00 |
| x^4 y^4 | 1.0242E-01 | 2.7816E+00 |
| x^2 y^6 | 6.8246E-02 | 1.8565E+00 |
| x^0 y^8 | 1.7090E-02 | 4.6154E-01 |
| x^10 y^0 | -5.1818E-03 | -5.7853E-01 |
| x^8 y^2 | -2.5922E-02 | -2.8948E+00 |
| x^6 y^4 | -5.1811E-02 | -5.7798E+00 |
| x^4 y^6 | -5.1830E-02 | -5.7876E+00 |
| x^2 y^8 | -2.5892E-02 | -2.8951E+00 |
| x^0 y^10 | -5.1748E-03 | -5.7759E-01 |
| x^12 y^0 | 1.1241E-03 | 5.3161E-01 |
| x^10 y^2 | 6.7420E-03 | 3.1898E+00 |
| x^8 y^4 | 1.6844E-02 | 7.9578E+00 |
| x^6 y^6 | 2.2475E-02 | 1.0634E+01 |
| x^4 y^8 | 1.6852E-02 | 7.9699E+00 |
| x^2 y^10 | 6.7366E-03 | 3.1909E+00 |
| x^0 y^12 | 1.1214E-03 | 5.3183E-01 |
| x^14 y^0 | -1.6701E-04 | -3.3001E-01 |
| x^12 y^2 | -1.1687E-03 | -2.3102E+00 |
| x^10 y^4 | -3.5070E-03 | -6.9231E+00 |
| x^8 y^6 | -5.8480E-03 | -1.1544E+01 |
| x^6 y^8 | -5.8456E-03 | -1.1565E+01 |
| x^4 y^10 | -3.5079E-03 | -6.9221E+00 |
| x^2 y^12 | -1.1718E-03 | -2.3111E+00 |
| x^0 y^14 | -1.6737E-04 | -3.2998E-01 |
| x^16 y^0 | 1.6072E-05 | 1.3015E-01 |
| x^14 y^2 | 1.2844E-04 | 1.0405E+00 |
| x^12 y^4 | 4.5125E-04 | 3.6438E+00 |
| x^10 y^6 | 8.9916E-04 | 7.2854E+00 |
| x^8 y^8 | 1.1266E-03 | 9.1164E+00 |
| x^6 y^10 | 9.0165E-04 | 7.2842E+00 |
| x^4 y^12 | 4.4933E-04 | 3.6424E+00 |
| x^2 y^14 | 1.2917E-04 | 1.0400E+00 |
| x^0 y^16 | 1.6148E-05 | 1.3000E-01 |
| x^18 y^0 | -9.0478E-07 | -2.9087E-02 |
| x^16 y^2 | -8.1033E-06 | -2.6152E-01 |
| x^14 y^4 | -3.2440E-05 | -1.0380E+00 |
| x^12 y^6 | -7.5897E-05 | -2.4586E+00 |
| x^10 y^8 | -1.1298E-04 | -3.6567E+00 |
| x^8 y^10 | -1.1353E-04 | -3.6396E+00 |
| x^6 y^12 | -7.6328E-05 | -2.4451E+00 |
| x^4 y^14 | -3.1815E-05 | -1.0501E+00 |
| x^2 y^16 | -7.8638E-06 | -2.6055E-01 |
| x^0 y^18 | -9.0016E-07 | -2.9234E-02 |
| x^20 y^0 | 2.2886E-08 | 2.7652E-03 |
| x^18 y^2 | 2.2750E-07 | 2.7771E-02 |
| x^16 y^4 | 9.6673E-07 | 1.1895E-01 |
| x^14 y^6 | 2.7824E-06 | 3.3903E-01 |
| x^12 y^8 | 4.5967E-06 | 5.7717E-01 |
| x^10 y^10 | 5.4493E-06 | 6.8803E-01 |
| x^8 y^12 | 4.9898E-06 | 5.6747E-01 |
| x^6 y^14 | 2.4797E-06 | 3.3625E-01 |
| x^4 y^16 | 1.0078E-06 | 1.2641E-01 |
| x^2 y^18 | 1.6508E-07 | 2.7377E-02 |
| x^0 y^20 | 2.3017E-08 | 2.8456E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.355 | mm | 0.0268 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 7.008 | mm | 0.0561 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.216 | mm | 0.0337 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.825 | mm | 0.0306 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.3 | mm | 0.051 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -6.053 | mm | 0.0484 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.517 | mm | 0.0121 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.353 | mm | 0.0188 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.43) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.67, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.151 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.151.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent's text labels some columns of the XY table with wrong powers (x^6 y^6 where x^4 y^8
  belongs, x^4 y^8 where x^2 y^10 belongs, x^2 y^10 where x^0 y^12 belongs and so on). The columns
  follow the regular order of the powers, so the terms were taken in that order.
- The stop lies 0.079 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 7.076), `f_element5` (calculated -5.352): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
