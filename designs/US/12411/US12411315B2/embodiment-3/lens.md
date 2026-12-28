# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US12411315B2/embodiment-3
- source: US12411315B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.8
- half_field_deg: 59.995
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Changzhou Raytech Optronics Co., Ltd., from the patent "Camera optical lens".
It has 8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The
focal length is 1.8 mm at f/1.8, with a half field of 59.995 degrees toward the corner of the image.
The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
different.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.835), (53.585, 0), (54.177, 46.0963).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.04 | 0.58 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | -35.714 | 0.619 | air | R2 in the patent |
| 3 | even asphere | 2.834 | 0.434 | 1.6501 / 21.44 | R3 in the patent, element 2 |
| 4 | even asphere | 4.018 | 0.449 | air | R4 in the patent |
| 5 | sphere | infinity | -0.044 | air | S1 in the patent, stop |
| 6 | even asphere | 4.394 | 0.283 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | 3.624 | 0.04 | air | R6 in the patent |
| 8 | even asphere | 2.088 | 0.792 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -2.003 | 0.189 | air | R8 in the patent |
| 10 | even asphere | -7.232 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 7.687 | 0.167 | air | R10 in the patent |
| 12 | even asphere | -9.043 | 0.536 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 16.906 | 0.058 | air | R12 in the patent |
| 14 | even asphere | 5.915 | 0.515 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.032 | 0.049 | air | R14 in the patent |
| 16 | even asphere | 1.422 | 0.403 | 1.5661 / 37.7 | R15 in the patent, element 8 |
| 17 | even asphere | 0.621 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.278 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 4.017 | 1.1221E-01 | -1.7243E-01 | 9.9811E-01 | -3.1960E+00 | 6.7537E+00 | -9.0422E+00 | 7.3506E+00 |
| 4 | 12.63 | 1.7437E-01 | 1.0202E-01 | -1.7314E-01 | 1.8705E+00 | -5.1589E+00 | 7.1238E+00 | -3.7840E+00 |
| 6 | 0.55673 | 8.5658E-02 | 1.6389E-02 | 2.7386E-02 | -8.0102E-02 | 0 | 0 | 0 |
| 7 | 4.9054 | -2.0188E-01 | 5.1102E-01 | -1.5968E+00 | 3.5897E+00 | -5.0223E+00 | 3.9416E+00 | -1.4186E+00 |
| 8 | 0.85735 | -2.0494E-01 | 3.7812E-01 | -9.3193E-01 | 1.4933E+00 | -1.4602E+00 | 6.5417E-01 | 1.3833E-01 |
| 9 | 0.66656 | -1.5900E-01 | 8.9520E-02 | 1.6799E-01 | -6.6741E-01 | 9.8259E-01 | -7.2930E-01 | 2.5177E-01 |
| 10 | 42.072 | -4.8327E-01 | 3.8187E-01 | -4.9147E-01 | 1.4986E+00 | -2.9556E+00 | 3.2810E+00 | -1.9134E+00 |
| 11 | 7.2285 | -2.6643E-01 | 2.0272E-01 | 3.2190E-02 | -2.5410E-01 | 3.2213E-01 | -1.9789E-01 | 5.7420E-02 |
| 12 | 39.379 | 4.7340E-02 | -1.1286E-01 | 2.2824E-01 | -3.0850E-01 | 2.2595E-01 | -7.9901E-02 | 1.1570E-02 |
| 13 | -2.5091 | 1.9769E-02 | -4.1645E-01 | 1.2463E-01 | 4.6890E-01 | -6.0426E-01 | 3.2556E-01 | -8.4338E-02 |
| 14 | 7.4151 | 2.6331E-01 | -5.5503E-01 | 5.9331E-01 | -2.9836E-01 | -7.2050E-02 | 1.6843E-01 | -8.6674E-02 |
| 15 | -0.69496 | 5.3805E-01 | -7.2255E-01 | 1.5851E+00 | -2.0944E+00 | 1.5797E+00 | -7.1903E-01 | 1.9708E-01 |
| 16 | -1.0256 | -4.4571E-01 | 1.2135E-01 | 1.7726E-01 | -2.3107E-01 | 1.2840E-01 | -4.0245E-02 | 7.3824E-03 |
| 17 | -3.0216 | -2.4217E-01 | 2.0139E-01 | -1.1423E-01 | 4.3717E-02 | -1.1258E-02 | 1.9164E-03 | -2.0663E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -3.2918E+00 | 6.1453E-01 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -1.8948E-01 | 0 |
| 9 | 0 | 0 |
| 10 | 4.5524E-01 | 0 |
| 11 | -6.2125E-03 | 0 |
| 12 | -3.4844E-04 | 0 |
| 13 | 8.5918E-03 | 0 |
| 14 | 2.0223E-02 | -1.8422E-03 |
| 15 | -2.9981E-02 | 1.9445E-03 |
| 16 | -7.4308E-04 | 3.1825E-05 |
| 17 | 1.2789E-05 | -3.4634E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -16.083 | 50 |
| x^4 y^0 | 8.6539E-02 | 3.3222E-01 |
| x^2 y^2 | 1.7316E-01 | 6.6550E-01 |
| x^0 y^4 | 8.6607E-02 | 3.3252E-01 |
| x^6 y^0 | -4.2581E-02 | -3.4750E-01 |
| x^4 y^2 | -1.2776E-01 | -1.0441E+00 |
| x^2 y^4 | -1.2780E-01 | -1.0456E+00 |
| x^0 y^6 | -4.2622E-02 | -3.4758E-01 |
| x^8 y^0 | 1.6912E-02 | 5.2214E-01 |
| x^6 y^2 | 6.7641E-02 | 2.0900E+00 |
| x^4 y^4 | 1.0149E-01 | 3.1348E+00 |
| x^2 y^6 | 6.7652E-02 | 2.0928E+00 |
| x^0 y^8 | 1.6920E-02 | 5.2174E-01 |
| x^10 y^0 | -4.9789E-03 | -6.3161E-01 |
| x^8 y^2 | -2.4894E-02 | -3.1589E+00 |
| x^6 y^4 | -4.9791E-02 | -6.3154E+00 |
| x^4 y^6 | -4.9784E-02 | -6.3160E+00 |
| x^2 y^8 | -2.4892E-02 | -3.1608E+00 |
| x^0 y^10 | -4.9782E-03 | -6.3141E-01 |
| x^12 y^0 | 1.0350E-03 | 5.4529E-01 |
| x^10 y^2 | 6.2105E-03 | 3.2722E+00 |
| x^8 y^4 | 1.5526E-02 | 8.1781E+00 |
| x^6 y^6 | 2.0698E-02 | 1.0908E+01 |
| x^4 y^8 | 1.5527E-02 | 8.1755E+00 |
| x^2 y^10 | 6.2089E-03 | 3.2727E+00 |
| x^0 y^12 | 1.0349E-03 | 5.4547E-01 |
| x^14 y^0 | -1.4590E-04 | -3.0691E-01 |
| x^12 y^2 | -1.0213E-03 | -2.1483E+00 |
| x^10 y^4 | -3.0638E-03 | -6.4451E+00 |
| x^8 y^6 | -5.1067E-03 | -1.0742E+01 |
| x^6 y^8 | -5.1067E-03 | -1.0744E+01 |
| x^4 y^10 | -3.0640E-03 | -6.4430E+00 |
| x^2 y^12 | -1.0217E-03 | -2.1480E+00 |
| x^0 y^14 | -1.4600E-04 | -3.0693E-01 |
| x^16 y^0 | 1.3252E-05 | 1.0396E-01 |
| x^14 y^2 | 1.0600E-04 | 8.3148E-01 |
| x^12 y^4 | 3.7103E-04 | 2.9114E+00 |
| x^10 y^6 | 7.4212E-04 | 5.8198E+00 |
| x^8 y^8 | 9.2754E-04 | 7.2780E+00 |
| x^6 y^10 | 7.4216E-04 | 5.8226E+00 |
| x^4 y^12 | 3.7095E-04 | 2.9121E+00 |
| x^2 y^14 | 1.0611E-04 | 8.3098E-01 |
| x^0 y^16 | 1.3254E-05 | 1.0391E-01 |
| x^18 y^0 | -6.9943E-07 | -1.8719E-02 |
| x^16 y^2 | -6.2984E-06 | -1.6853E-01 |
| x^14 y^4 | -2.5198E-05 | -6.7362E-01 |
| x^12 y^6 | -5.8760E-05 | -1.5740E+00 |
| x^10 y^8 | -8.8151E-05 | -2.3583E+00 |
| x^8 y^10 | -8.8141E-05 | -2.3582E+00 |
| x^6 y^12 | -5.8753E-05 | -1.5731E+00 |
| x^4 y^14 | -2.5191E-05 | -6.7397E-01 |
| x^2 y^16 | -6.2684E-06 | -1.6869E-01 |
| x^0 y^18 | -6.9546E-07 | -1.8733E-02 |
| x^20 y^0 | 1.6266E-08 | 1.3166E-03 |
| x^18 y^2 | 1.6350E-07 | 1.3228E-02 |
| x^16 y^4 | 7.3446E-07 | 5.9098E-02 |
| x^14 y^6 | 1.9581E-06 | 1.5876E-01 |
| x^12 y^8 | 3.4229E-06 | 2.7843E-01 |
| x^10 y^10 | 4.1109E-06 | 3.3157E-01 |
| x^8 y^12 | 3.4218E-06 | 2.7640E-01 |
| x^6 y^14 | 1.9529E-06 | 1.5804E-01 |
| x^4 y^16 | 7.3358E-07 | 5.9097E-02 |
| x^2 y^18 | 1.5860E-07 | 1.3438E-02 |
| x^0 y^20 | 1.5820E-08 | 1.3275E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.986 | mm | 0.0319 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 12.813 | mm | 0.103 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -43.478 | mm | 0.348 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 2.009 | mm | 0.0161 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.391 | mm | 0.0431 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -10.709 | mm | 0.0857 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.653 | mm | 0.0132 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.371 | mm | 0.019 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.835) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.585, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.177, 46.0963) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.398 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.398.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent's text labels some columns of the XY table with wrong powers (x^6 y^6 where x^4 y^8
  belongs, x^4 y^8 where x^2 y^10 belongs, x^2 y^10 where x^0 y^12 belongs and so on). The columns
  follow the regular order of the powers, so the terms were taken in that order.
- The stop lies 0.044 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 12.93), `f_element5` (calculated -5.444): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
