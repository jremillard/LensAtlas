# Wide-angle lens with freeform surfaces, 7 elements, 1.728 mm, f/1.85

- lens: US11966017B2/embodiment-2
- source: US11966017B2
- example: Embodiment 2, tables 4, 5, 6
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.728
- f_number: 1.85
- half_field_deg: 60.56
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
7 elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.728 mm at f/1.85, with a half field of 60.56 degrees toward the corner of the image. The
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
- Stop: surface 3.
- Entrance pupil diameter 0.934.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.64), (53.725, 0), (54.7975, 46.7516).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -18.118 | 0.396 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 1.772 | 1.564 | air | R2 in the patent |
| 3 | sphere | infinity | -0.086 | air | S1 in the patent, stop |
| 4 | even asphere | 1.989 | 0.686 | 1.5444 / 56.43 | R3 in the patent, element 2 |
| 5 | even asphere | -2.043 | 0.04 | air | R4 in the patent |
| 6 | even asphere | -7.064 | 0.285 | 1.566 / 37.7 | R5 in the patent, element 3 |
| 7 | even asphere | -32.958 | 0.394 | air | R6 in the patent |
| 8 | even asphere | 25.296 | 0.25 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 2.285 | 0.066 | air | R8 in the patent |
| 10 | even asphere | 4.045 | 0.575 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -4.717 | 0.195 | air | R10 in the patent |
| 12 | even asphere | -4.035 | 0.746 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -1.002 | 0.04 | air | R12 in the patent |
| 14 | XY polynomial | 1.313 | 0.4 | 1.68 / 18.4 | R13 in the patent, element 7 |
| 15 | XY polynomial | 0.707 | 0.7 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.25 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10 | 1.8701E-01 | -1.5949E-01 | 1.1370E-01 | -6.4541E-02 | 2.7069E-02 | -7.9973E-03 | 1.5578E-03 |
| 2 | 0.97133 | 2.3225E-01 | -4.9308E-02 | -2.0980E-01 | 5.7946E-01 | -7.9213E-01 | 6.4626E-01 | -3.0353E-01 |
| 4 | 0.43974 | 5.8544E-03 | 1.0769E-01 | -8.5966E-01 | 4.1379E+00 | -1.2446E+01 | 2.3554E+01 | -2.7588E+01 |
| 5 | -10 | 3.0304E-01 | -1.4663E+00 | 5.3020E+00 | -1.4891E+01 | 3.0674E+01 | -4.3839E+01 | 4.0221E+01 |
| 6 | -2.3437 | 3.1675E-01 | -1.6875E+00 | 5.6038E+00 | -1.4604E+01 | 2.6452E+01 | -3.1262E+01 | 2.1869E+01 |
| 7 | 10 | -2.1692E-01 | -1.7163E-02 | -1.9178E-04 | 6.2713E-02 | -9.8165E-02 | 2.3998E-01 | -3.9104E-01 |
| 8 | 9.7176 | -4.1916E-01 | 3.2109E-01 | -7.6824E-01 | -1.4430E-01 | 5.4120E+00 | -1.1881E+01 | 1.2312E+01 |
| 9 | 0.90629 | -6.0080E-01 | 1.7598E+00 | -4.2352E+00 | 6.8495E+00 | -7.2809E+00 | 5.0476E+00 | -2.2014E+00 |
| 10 | 2.9678 | -4.7127E-01 | 1.8116E+00 | -3.8264E+00 | 5.0663E+00 | -4.4044E+00 | 2.5110E+00 | -9.1684E-01 |
| 11 | -1.6125 | -7.4129E-02 | 3.1306E-01 | -6.7598E-01 | 9.7532E-01 | -1.0134E+00 | 7.4839E-01 | -3.6838E-01 |
| 12 | 1.7399 | 2.0800E-01 | -2.2973E-01 | 2.6016E-01 | -2.4880E-01 | 1.4784E-01 | -3.8523E-02 | -3.2028E-03 |
| 13 | -5.7073 | -1.8385E-01 | 3.6778E-01 | -5.7759E-01 | 7.2276E-01 | -6.1980E-01 | 3.3970E-01 | -1.1132E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.7850E-04 | 9.0862E-06 |
| 2 | 6.5737E-02 | -4.3645E-03 |
| 4 | 1.8321E+01 | -5.3335E+00 |
| 5 | -2.1198E+01 | 4.8500E+00 |
| 6 | -7.7276E+00 | 9.8134E-01 |
| 7 | 2.1867E-01 | 2.0410E-02 |
| 8 | -6.6294E+00 | 1.4978E+00 |
| 9 | 5.4773E-01 | -5.9368E-02 |
| 10 | 2.0050E-01 | -2.0780E-02 |
| 11 | 1.0528E-01 | -1.2868E-02 |
| 12 | 3.8925E-03 | -6.0384E-04 |
| 13 | 1.9684E-02 | -1.4408E-03 |

| term | surface 14 | surface 15 |
|---|---|---|
| K | -2.6686 | -3.9794 |
| x^4 y^0 | -2.8714E-01 | -1.1642E-01 |
| x^2 y^2 | -5.7755E-01 | -2.3707E-01 |
| x^0 y^4 | -2.8624E-01 | -1.1451E-01 |
| x^6 y^0 | 2.1357E-01 | 4.9700E-02 |
| x^4 y^2 | 6.4036E-01 | 1.5213E-01 |
| x^2 y^4 | 6.4590E-01 | 1.5564E-01 |
| x^0 y^6 | 2.1204E-01 | 4.7194E-02 |
| x^8 y^0 | -1.6734E-01 | -2.1010E-02 |
| x^6 y^2 | -6.6509E-01 | -8.4100E-02 |
| x^4 y^4 | -9.9955E-01 | -1.2792E-01 |
| x^2 y^6 | -6.7037E-01 | -8.5711E-02 |
| x^0 y^8 | -1.6726E-01 | -2.0363E-02 |
| x^10 y^0 | 1.1358E-01 | 7.0911E-03 |
| x^8 y^2 | 5.6612E-01 | 3.5331E-02 |
| x^6 y^4 | 1.1326E+00 | 7.0670E-02 |
| x^4 y^6 | 1.1323E+00 | 7.0285E-02 |
| x^2 y^8 | 5.6700E-01 | 3.5621E-02 |
| x^0 y^10 | 1.1415E-01 | 7.2168E-03 |
| x^12 y^0 | -6.0976E-02 | -1.6069E-03 |
| x^10 y^2 | -3.6619E-01 | -9.6786E-03 |
| x^8 y^4 | -9.1615E-01 | -2.4239E-02 |
| x^6 y^6 | -1.2216E+00 | -3.1958E-02 |
| x^4 y^8 | -9.1534E-01 | -2.4156E-02 |
| x^2 y^10 | -3.6506E-01 | -9.6539E-03 |
| x^0 y^12 | -6.0984E-02 | -1.6020E-03 |
| x^14 y^0 | 2.4152E-02 | 2.1871E-04 |
| x^12 y^2 | 1.6927E-01 | 1.5311E-03 |
| x^10 y^4 | 5.0741E-01 | 4.6435E-03 |
| x^8 y^6 | 8.4594E-01 | 7.6650E-03 |
| x^6 y^8 | 8.4641E-01 | 7.7605E-03 |
| x^4 y^10 | 5.0762E-01 | 4.6016E-03 |
| x^2 y^12 | 1.6918E-01 | 1.5255E-03 |
| x^0 y^14 | 2.4015E-02 | 2.0662E-04 |
| x^16 y^0 | -6.4382E-03 | -1.4695E-05 |
| x^14 y^2 | -5.1482E-02 | -1.1645E-04 |
| x^12 y^4 | -1.7986E-01 | -3.9214E-04 |
| x^10 y^6 | -3.5966E-01 | -8.0505E-04 |
| x^8 y^8 | -4.5009E-01 | -1.0229E-03 |
| x^6 y^10 | -3.5933E-01 | -7.8574E-04 |
| x^4 y^12 | -1.8091E-01 | -4.0762E-04 |
| x^2 y^14 | -5.1751E-02 | -1.3535E-04 |
| x^0 y^16 | -6.4125E-03 | -1.7661E-05 |
| x^18 y^0 | 1.0031E-03 | -3.3099E-09 |
| x^16 y^2 | 8.9897E-03 | 4.2450E-08 |
| x^14 y^4 | 3.6089E-02 | -1.1837E-07 |
| x^12 y^6 | 8.4242E-02 | -5.2057E-07 |
| x^10 y^8 | 1.2632E-01 | -7.1429E-06 |
| x^8 y^10 | 1.2614E-01 | -8.0022E-07 |
| x^6 y^12 | 8.4074E-02 | 1.3669E-06 |
| x^4 y^14 | 3.6243E-02 | 2.8266E-06 |
| x^2 y^16 | 8.9827E-03 | -3.6060E-06 |
| x^0 y^18 | 1.0027E-03 | -6.9587E-07 |
| x^20 y^0 | -6.7601E-05 | 4.4489E-08 |
| x^18 y^2 | -6.6729E-04 | 4.7581E-07 |
| x^16 y^4 | -3.0556E-03 | 1.3355E-06 |
| x^14 y^6 | -8.2162E-03 | 3.3401E-06 |
| x^12 y^8 | -1.4290E-02 | 9.4261E-06 |
| x^10 y^10 | -1.7066E-02 | 1.1385E-05 |
| x^8 y^12 | -1.4389E-02 | 4.5008E-06 |
| x^6 y^14 | -8.0776E-03 | 1.0216E-06 |
| x^4 y^16 | -2.9741E-03 | 3.9695E-06 |
| x^2 y^18 | -6.3927E-04 | 3.5762E-06 |
| x^0 y^20 | -6.7601E-05 | 2.8583E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.728 | mm | 0.00691 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -2.94 | mm | 0.0235 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 1.96 | mm | 0.0157 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -15.873 | mm | 0.127 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.68 | mm | 0.0294 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 4.081 | mm | 0.0326 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 2.245 | mm | 0.018 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -3.052 | mm | 0.0244 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.64) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.725, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.7975, 46.7516) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.711 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.711.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- Two numbers are damaged in the patent office's text: A12 of R9 was read as -4.4044E+00 and x^14
  y^6 of R14 as 3.3401E-06.
- The stop lies 0.086 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element4` (calculated -3.71): the focal lengths of this patent do not belong
  to the d line, although the table gives indices without naming another line. With the indices at
  0.555 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
