# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US11947188B2/embodiment-1
- source: US11947188B2
- example: Embodiment 1, tables 1, 2, 3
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

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens
including eight lenses of −+++−−+− or −−++−++− refractive powers". It has 8 elements with 2 freeform
surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal length is 1.8 mm at f/1.8,
with a half field of 59.995 degrees toward the corner of the image. The free form corrects the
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
- Stop: surface 5.
- Entrance pupil diameter 1.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.185), (53.575, 0), (54.177, 46.0963).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.496 | 0.568 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 10.398 | 0.784 | air | R2 in the patent |
| 3 | even asphere | 2.03 | 0.301 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 2.758 | 0.407 | air | R4 in the patent |
| 5 | sphere | infinity | -0.072 | air | S1 in the patent, stop |
| 6 | even asphere | 2.639 | 0.487 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -12.708 | 0.101 | air | R6 in the patent |
| 8 | even asphere | -195.153 | 0.492 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.739 | 0.096 | air | R8 in the patent |
| 10 | even asphere | -11.748 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 4.71 | 0.157 | air | R10 in the patent |
| 12 | even asphere | -3.555 | 0.556 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 12.007 | 0.047 | air | R12 in the patent |
| 14 | even asphere | 3.244 | 0.465 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.02 | 0.04 | air | R14 in the patent |
| 16 | XY polynomial | 1.539 | 0.4 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | XY polynomial | 0.655 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.32 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -23.576 | 8.4781E-02 | -4.3088E-02 | 1.7907E-02 | -5.5452E-03 | 1.2299E-03 | -1.8774E-04 | 1.8682E-05 |
| 2 | 10 | 2.8988E-01 | -2.9551E-01 | 4.1940E-01 | -4.9668E-01 | 4.3020E-01 | -2.4986E-01 | 9.0872E-02 |
| 3 | -0.57726 | 6.5784E-02 | 2.3002E-01 | -1.2799E+00 | 4.6792E+00 | -9.6718E+00 | 1.1546E+01 | -7.3519E+00 |
| 4 | 8.4817 | 1.1252E-01 | -1.2579E-01 | 9.9980E-01 | -2.2968E+00 | 2.4024E+00 | 5.5732E-01 | -2.2500E+00 |
| 6 | -2.0357 | 3.9647E-02 | 4.5229E-02 | -1.2096E-01 | 2.9424E-01 | -2.8280E-01 | 0 | 0 |
| 7 | 8.5624 | -1.4755E-01 | -1.7306E-01 | 7.4306E-01 | -1.7805E+00 | 2.7887E+00 | -1.6653E+00 | 0 |
| 8 | -10 | -1.3645E-01 | -1.4656E-01 | -9.3630E-02 | 1.1005E+00 | -2.3301E+00 | 2.7573E+00 | -1.2432E+00 |
| 9 | 0.95484 | -3.8823E-02 | -2.4998E-01 | 5.0086E-01 | -7.1115E-01 | 4.5207E-01 | 6.1536E-01 | -1.3724E+00 |
| 10 | -10.002 | -2.9521E-01 | -3.2897E-01 | 1.1712E+00 | -2.7607E+00 | 4.3094E+00 | -3.8908E+00 | 1.5623E+00 |
| 11 | -9.9241 | -1.5770E-01 | -2.2772E-01 | 9.0230E-01 | -1.7454E+00 | 2.2303E+00 | -1.6810E+00 | 6.6656E-01 |
| 12 | -6.7331 | -5.8327E-03 | -1.2701E-01 | 3.1985E-01 | -7.2015E-01 | 1.2152E+00 | -1.0853E+00 | 4.7452E-01 |
| 13 | -1.2369 | 1.5761E-02 | -1.6136E+00 | 2.9787E+00 | -2.3881E+00 | 2.5033E-01 | 1.2446E+00 | -1.1283E+00 |
| 14 | 2.2751 | 3.9393E-01 | -1.2938E+00 | 2.2224E+00 | -2.3652E+00 | 1.4459E+00 | -4.5080E-01 | 3.3072E-02 |
| 15 | -0.68986 | 8.5369E-01 | -6.3175E-01 | 7.0465E-01 | -1.0475E+00 | 9.8020E-01 | -5.3399E-01 | 1.6892E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.0893E-06 | 2.8266E-08 |
| 2 | -1.8417E-02 | 1.5546E-03 |
| 3 | 1.8746E+00 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 8.0533E-01 | 0 |
| 10 | -9.0229E-02 | 0 |
| 11 | -1.0755E-01 | 0 |
| 12 | -8.1412E-02 | 0 |
| 13 | 4.2417E-01 | -6.1173E-02 |
| 14 | 1.6321E-02 | -3.0832E-03 |
| 15 | -2.8900E-02 | 2.0745E-03 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -1.2003 | -3.5711 |
| x^4 y^0 | -2.1204E-01 | -2.0130E-01 |
| x^2 y^2 | -4.2158E-01 | -3.9890E-01 |
| x^0 y^4 | -2.1151E-01 | -2.0062E-01 |
| x^6 y^0 | -3.8301E-01 | 1.3041E-01 |
| x^4 y^2 | -1.1507E+00 | 3.8977E-01 |
| x^2 y^4 | -1.1508E+00 | 3.8954E-01 |
| x^0 y^6 | -3.8328E-01 | 1.3031E-01 |
| x^8 y^0 | 9.0681E-01 | -4.9166E-02 |
| x^6 y^2 | 3.6276E+00 | -1.9661E-01 |
| x^4 y^4 | 5.4420E+00 | -2.9447E-01 |
| x^2 y^6 | 3.6277E+00 | -1.9659E-01 |
| x^0 y^8 | 9.0696E-01 | -4.9181E-02 |
| x^10 y^0 | -8.9068E-01 | 5.0661E-03 |
| x^8 y^2 | -4.4534E+00 | 2.5461E-02 |
| x^6 y^4 | -8.9067E+00 | 5.0912E-02 |
| x^4 y^6 | -8.9075E+00 | 5.0764E-02 |
| x^2 y^8 | -4.4537E+00 | 2.5298E-02 |
| x^0 y^10 | -8.9064E-01 | 5.0919E-03 |
| x^12 y^0 | 5.0223E-01 | 3.5545E-03 |
| x^10 y^2 | 3.0135E+00 | 2.1310E-02 |
| x^8 y^4 | 7.5339E+00 | 5.3276E-02 |
| x^6 y^6 | 1.0045E+01 | 7.1039E-02 |
| x^4 y^8 | 7.5335E+00 | 5.3301E-02 |
| x^2 y^10 | 3.0133E+00 | 2.1356E-02 |
| x^0 y^12 | 5.0211E-01 | 3.5361E-03 |
| x^14 y^0 | -1.7475E-01 | -1.6827E-03 |
| x^12 y^2 | -1.2233E+00 | -1.1776E-02 |
| x^10 y^4 | -3.6699E+00 | -3.5339E-02 |
| x^8 y^6 | -6.1164E+00 | -5.8896E-02 |
| x^6 y^8 | -6.1164E+00 | -5.8887E-02 |
| x^4 y^10 | -3.6695E+00 | -3.5333E-02 |
| x^2 y^12 | -1.2232E+00 | -1.1784E-02 |
| x^0 y^14 | -1.7474E-01 | -1.6804E-03 |
| x^16 y^0 | 3.7499E-02 | 3.2753E-04 |
| x^14 y^2 | 2.9998E-01 | 2.6198E-03 |
| x^12 y^4 | 1.0499E+00 | 9.1679E-03 |
| x^10 y^6 | 2.0996E+00 | 1.8338E-02 |
| x^8 y^8 | 2.6247E+00 | 2.2916E-02 |
| x^6 y^10 | 2.0999E+00 | 1.8344E-02 |
| x^4 y^12 | 1.0500E+00 | 9.1671E-03 |
| x^2 y^14 | 2.9988E-01 | 2.6218E-03 |
| x^0 y^16 | 3.7529E-02 | 3.2925E-04 |
| x^18 y^0 | -4.6001E-03 | -3.1388E-05 |
| x^16 y^2 | -4.1403E-02 | -2.8261E-04 |
| x^14 y^4 | -1.6561E-01 | -1.1303E-03 |
| x^12 y^6 | -3.8639E-01 | -2.6365E-03 |
| x^10 y^8 | -5.7968E-01 | -3.9557E-03 |
| x^8 y^10 | -5.7965E-01 | -3.9550E-03 |
| x^6 y^12 | -3.8642E-01 | -2.6362E-03 |
| x^4 y^14 | -1.6558E-01 | -1.1288E-03 |
| x^2 y^16 | -4.1288E-02 | -2.8222E-04 |
| x^0 y^18 | -4.6099E-03 | -3.2086E-05 |
| x^20 y^0 | 2.4856E-04 | 1.2119E-06 |
| x^18 y^2 | 2.4868E-03 | 1.2150E-05 |
| x^16 y^4 | 1.1197E-02 | 5.4719E-05 |
| x^14 y^6 | 2.9880E-02 | 1.4598E-04 |
| x^12 y^8 | 5.2277E-02 | 2.5550E-04 |
| x^10 y^10 | 6.2710E-02 | 3.0646E-04 |
| x^8 y^12 | 5.2278E-02 | 2.5508E-04 |
| x^6 y^14 | 2.9807E-02 | 1.4509E-04 |
| x^4 y^16 | 1.1132E-02 | 5.4212E-05 |
| x^2 y^18 | 2.4630E-03 | 1.1998E-05 |
| x^0 y^20 | 2.4929E-04 | 1.3068E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.63 | mm | 0.029 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 9.89 | mm | 0.0791 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.05 | mm | 0.0324 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.21 | mm | 0.0257 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -4.87 | mm | 0.039 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -4.96 | mm | 0.0397 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.48 | mm | 0.0118 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.26 | mm | 0.0181 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.185) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.575, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.177, 46.0963) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.199 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.199.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.072 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 9.991), `f_element5` (calculated -4.915),
  `f_element8` (calculated -2.278): the focal lengths of this patent do not belong to the d line,
  although the table gives indices without naming another line. With the indices at 0.555 µm,
  estimated from the Abbe numbers, all of these agree.
- **Doubtful value** `ih_d`: printed 3, calculated 3.075. No misprint was found that explains it.
- A second AI compared the numbers with the source and found no mistake.
