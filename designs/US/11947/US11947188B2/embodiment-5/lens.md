# Wide-angle lens with freeform surfaces, 8 elements, 2.12 mm, f/2

- lens: US11947188B2/embodiment-5
- source: US11947188B2
- example: Embodiment 5, tables 13, 14, 15
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2
- half_field_deg: 60.935
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens
including eight lenses of −+++−−+− or −−++−++− refractive powers". It has 8 elements with 2 freeform
surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal length is 2.12 mm at f/2,
with a half field of 60.935 degrees toward the corner of the image. The free form corrects the
distortion of the rectangular image, so x, y and the diagonal are different.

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
- Entrance pupil diameter 1.058.
- Fields, field angle in deg as (x, y): (0, 0), (0, 38.945), (49.17, 0), (55.2107, 47.1904).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -12.971 | 0.362 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 2.176 | 0.412 | air | R2 in the patent |
| 3 | sphere | infinity | -0.102 | air | S1 in the patent, stop |
| 4 | XY polynomial | 2.311 | 0.174 | 1.5444 / 55.82 | R3 in the patent, element 2 |
| 5 | XY polynomial | 1.971 | 0.05 | air | R4 in the patent |
| 6 | even asphere | 2.033 | 0.251 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -2.898 | 0.05 | air | R6 in the patent |
| 8 | even asphere | -3.607 | 0.334 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | -2.258 | 0.051 | air | R8 in the patent |
| 10 | even asphere | 3.377 | 0.222 | 1.6613 / 20.37 | R9 in the patent, element 5 |
| 11 | even asphere | 2.047 | 0.171 | air | R10 in the patent |
| 12 | even asphere | 7.137 | 0.548 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | even asphere | -3.181 | 0.188 | air | R12 in the patent |
| 14 | even asphere | -1.53 | 0.693 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | -0.879 | 0.035 | air | R14 in the patent |
| 16 | even asphere | 1.727 | 0.538 | 1.6449 / 22.54 | R15 in the patent, element 8 |
| 17 | even asphere | 0.78 | 0.482 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.455 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -378.76 | 2.8899E-01 | -3.7804E-01 | 3.0662E-01 | -2.0338E-01 | 8.2837E-02 | -1.9018E-02 | 8.8737E-03 |
| 2 | -1.9005 | 6.5298E-01 | -3.2777E-01 | -2.3153E+00 | 1.9471E+01 | -6.9434E+01 | 1.2303E+02 | -9.4125E+01 |
| 6 | -1.1311 | -1.5104E-02 | -2.0249E-02 | -1.6611E-02 | -3.5932E-03 | -9.1225E-03 | -9.9331E-03 | -2.7289E-02 |
| 7 | -34.75 | 6.1257E-02 | 2.8261E-01 | -3.0986E-01 | -3.8168E-01 | 5.9692E-01 | 1.9065E+00 | -3.1640E+00 |
| 8 | -38.951 | 1.8525E-01 | -5.8863E-02 | -3.7604E-01 | 1.3770E-01 | 4.4965E-01 | -1.9401E-01 | -1.2465E+00 |
| 9 | 0.10468 | -1.3641E-01 | 6.0896E-01 | -2.9561E+00 | 5.8201E+00 | -6.1814E+00 | 2.0673E+00 | 5.1800E-01 |
| 10 | -13.845 | -5.2530E-01 | 1.3584E+00 | -4.6134E+00 | 8.5431E+00 | -1.1144E+01 | 7.9610E+00 | -1.9011E+00 |
| 11 | -0.52897 | -4.9622E-01 | 1.0322E+00 | -2.3706E+00 | 3.2102E+00 | -2.6880E+00 | 1.2661E+00 | -2.2349E-01 |
| 12 | -80.762 | -1.8826E-01 | 4.0580E-01 | -7.7517E-01 | 1.0814E+00 | -1.0017E+00 | 5.3918E-01 | -1.1269E-01 |
| 13 | 3.3853 | 5.0288E-02 | -6.7004E-01 | 2.7513E+00 | -6.8883E+00 | 9.9177E+00 | -8.5780E+00 | 4.5030E+00 |
| 14 | -0.01364 | 3.9393E-01 | -6.8096E-01 | 1.7059E+00 | -3.1164E+00 | 3.1144E+00 | -1.6831E+00 | 4.5677E-01 |
| 15 | -2.3978 | 2.5426E-02 | 6.3188E-02 | -3.0213E-01 | 7.7250E-01 | -9.8609E-01 | 6.4098E-01 | -2.0489E-01 |
| 16 | -11.988 | -7.1144E-02 | -3.7198E-01 | 8.1978E-01 | -1.2497E+00 | 1.3103E+00 | -9.1447E-01 | 3.9146E-01 |
| 17 | -4.1853 | -1.4948E-01 | 9.4530E-02 | -5.0261E-02 | 2.0450E-02 | -6.3927E-03 | 1.4444E-03 | -2.1548E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.4734E-03 | 6.2456E-04 |
| 2 | -5.3025E+00 | 3.3916E+01 |
| 6 | -8.9875E-01 | -5.7013E+00 |
| 7 | 2.8089E+00 | -8.8497E+00 |
| 8 | 3.3845E+00 | -4.2131E+00 |
| 9 | -4.5825E-01 | 2.7506E+00 |
| 10 | 4.6098E-01 | 4.0481E-01 |
| 11 | 1.0333E-02 | 7.5888E-04 |
| 12 | 1.4102E-03 | -3.2460E-03 |
| 13 | -1.3343E+00 | 1.7414E-01 |
| 14 | -4.4860E-02 | -5.5949E-04 |
| 15 | 2.5302E-02 | 1.9253E-04 |
| 16 | -9.0774E-02 | 8.6620E-03 |
| 17 | 1.8664E-05 | -6.9763E-07 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | 4.7177 | -2.3098 |
| x^4 y^0 | 2.1992E-01 | -3.8308E-02 |
| x^2 y^2 | 4.4340E-01 | -7.3567E-02 |
| x^0 y^4 | 2.2003E-01 | -3.8409E-02 |
| x^6 y^0 | -9.3674E-01 | -1.6907E-02 |
| x^4 y^2 | -2.8195E+00 | -8.0159E-02 |
| x^2 y^4 | -2.8126E+00 | -4.5722E-02 |
| x^0 y^6 | -9.3729E-01 | -1.6170E-02 |
| x^8 y^0 | 4.6081E+00 | 3.7744E-02 |
| x^6 y^2 | 1.8423E+01 | 1.4738E-01 |
| x^4 y^4 | 2.7604E+01 | 2.5640E-01 |
| x^2 y^6 | 1.8441E+01 | 1.4035E-01 |
| x^0 y^8 | 4.6045E+00 | 3.3511E-02 |
| x^10 y^0 | -1.5350E+01 | 1.1690E-01 |
| x^8 y^2 | -7.6789E+01 | 9.5996E-01 |
| x^6 y^4 | -1.5345E+02 | 1.3912E+00 |
| x^4 y^6 | -1.5363E+02 | 1.1845E+00 |
| x^2 y^8 | -7.6706E+01 | 5.5179E-01 |
| x^0 y^10 | -1.5358E+01 | 1.1090E-01 |
| x^12 y^0 | 3.3036E+01 | 1.5239E-01 |
| x^10 y^2 | 1.9843E+02 | 1.1825E+00 |
| x^8 y^4 | 4.9610E+02 | 3.0409E+00 |
| x^6 y^6 | 6.6131E+02 | 3.7009E+00 |
| x^4 y^8 | 4.9673E+02 | 3.0853E+00 |
| x^2 y^10 | 1.9844E+02 | 9.7836E-01 |
| x^0 y^12 | 3.3021E+01 | 1.4954E-01 |
| x^14 y^0 | -3.2727E+01 | 2.9796E-02 |
| x^12 y^2 | -2.2813E+02 | 1.3180E-02 |
| x^10 y^4 | -6.8443E+02 | 1.4295E+00 |
| x^8 y^6 | -1.1400E+03 | -3.1975E-01 |
| x^6 y^8 | -1.1414E+03 | -2.5965E+00 |
| x^4 y^10 | -6.8383E+02 | 2.1986E+00 |
| x^2 y^12 | -2.2844E+02 | 7.3874E-01 |
| x^0 y^14 | -3.2744E+01 | 1.1795E-02 |
| x^16 y^0 | -7.6215E-01 | -7.1100E-01 |
| x^14 y^2 | -3.6348E+00 | -6.4658E+00 |
| x^12 y^4 | -2.8926E+01 | -3.1999E+01 |
| x^10 y^6 | -5.0408E+01 | -3.6538E+01 |
| x^8 y^8 | -6.2676E+01 | -5.7354E+01 |
| x^6 y^10 | -3.8484E+01 | -6.1156E+01 |
| x^4 y^12 | -2.8881E+01 | -2.2767E+01 |
| x^2 y^14 | -5.2005E+00 | -4.7092E+00 |
| x^0 y^16 | -7.3022E-01 | -6.6948E-01 |
| x^18 y^0 | -1.0568E+01 | -2.2751E+00 |
| x^16 y^2 | -9.6921E+01 | -2.5950E+01 |
| x^14 y^4 | -3.8216E+02 | -3.3587E+01 |
| x^12 y^6 | -9.1737E+02 | -3.0933E+02 |
| x^10 y^8 | -1.3421E+03 | -2.5387E+02 |
| x^8 y^10 | -1.3525E+03 | -3.3137E+02 |
| x^6 y^12 | -9.3037E+02 | -9.2937E+01 |
| x^4 y^14 | -3.9730E+02 | -1.0546E+02 |
| x^2 y^16 | -9.5099E+01 | -2.2033E+01 |
| x^0 y^18 | -1.0351E+01 | -2.1139E+00 |
| x^20 y^0 | 4.8356E+01 | -2.7823E+00 |
| x^18 y^2 | 4.8309E+02 | -3.1258E+01 |
| x^16 y^4 | 2.1890E+03 | -1.3446E+02 |
| x^14 y^6 | 5.8321E+03 | -5.2692E+02 |
| x^12 y^8 | 1.0511E+04 | -5.6439E+02 |
| x^10 y^10 | 1.1957E+04 | -6.5189E+02 |
| x^8 y^12 | 9.9947E+03 | -3.7579E+02 |
| x^6 y^14 | 5.7557E+03 | -3.3928E+02 |
| x^4 y^16 | 2.0001E+03 | -4.1947E+01 |
| x^2 y^18 | 4.8517E+02 | -3.9249E+01 |
| x^0 y^20 | 4.8796E+01 | -3.1113E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.38 | mm | 0.027 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -29.83 | mm | 0.239 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.23 | mm | 0.0178 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 10.16 | mm | 0.0813 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.32 | mm | 0.0666 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 4.1 | mm | 0.051 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 2.74 | mm | 0.0219 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.81 | mm | 0.0225 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 38.945) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (49.17, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (55.2107, 47.1904) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.124 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.124.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent's text labels some columns of the XY table with wrong powers (x^2 y^10 where x^2 y^12
  belongs, x^0 y^12 where x^0 y^14 belongs, x^14 y^0 where x^16 y^0 belongs and so on). The columns
  follow the regular order of the powers, so the terms were taken in that order.
- The stop lies 0.102 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element5` (calculated -8.419), `f_element8` (calculated -2.838): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
