# Wide-angle lens with freeform surfaces, 7 elements, 3.393 mm, f/2.24

- lens: US12001081B2/embodiment-1
- source: US12001081B2
- example: Embodiment 1, tables 1, 2, 3, 4
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.393
- f_number: 2.24
- half_field_deg: 57.05
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Changzhou Raytech Optronics Co., Ltd., from the patent "Camera optical lens".
It has 7 elements with one freeform surface (XY polynomial up to order 20) and 13 even aspheres. The
focal length is 3.393 mm at f/2.24, with a half field of 57.05 degrees toward the corner of the
image. The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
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
- Stop: surface 3.
- Entrance pupil diameter 1.5147.
- Fields, field angle in deg as (x, y): (0, 0), (50.9853, 42.79).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | infinity | 0.412 | 1.544 / 56.03 | S1 in the patent, element 1 |
| 2 | even asphere | 12.0125 | 0.802 | air | S2 in the patent |
| 3 | sphere | infinity | 0.152 | air | STOP in the patent, stop |
| 4 | even asphere | 29.2301 | 0.782 | 1.544 / 56.03 | S3 in the patent, element 2 |
| 5 | even asphere | -2.5152 | 0.066 | air | S4 in the patent |
| 6 | even asphere | -9.4564 | 0.651 | 1.544 / 56.03 | S5 in the patent, element 3 |
| 7 | even asphere | -9.3871 | 0.357 | air | S6 in the patent |
| 8 | even asphere | -7.9856 | 0.35 | 1.67 / 19.39 | S7 in the patent, element 4 |
| 9 | even asphere | -51.1684 | 0.184 | air | S8 in the patent |
| 10 | even asphere | infinity | 0.822 | 1.544 / 56.03 | S9 in the patent, element 5 |
| 11 | even asphere | -2.44114 | 0.05 | air | S10 in the patent |
| 12 | even asphere | 4.50532 | 0.428 | 1.67 / 19.39 | S11 in the patent, element 6 |
| 13 | even asphere | 3.29178 | 0.399 | air | S12 in the patent |
| 14 | even asphere | 1.24048 | 0.471 | 1.615 / 25.94 | S13 in the patent, element 7 |
| 15 | XY polynomial | 0.88426 | 0.878 | air | S14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.517 / 64.2 | S15 in the patent |
| 17 | sphere | infinity | 0.284 | air | S16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.4429E-02 | -3.2052E-02 | 2.9280E-02 | -2.1986E-02 | 1.1530E-02 | -3.3216E-03 | 2.8719E-04 |
| 2 | 0 | 1.1088E-01 | -9.4936E-02 | 2.4985E-01 | -4.8946E-01 | 6.4156E-01 | -5.2980E-01 | 2.6536E-01 |
| 4 | 0 | -4.5434E-02 | -3.7749E-02 | 1.3033E-01 | -7.2405E-01 | 1.9519E+00 | -3.1757E+00 | 2.9958E+00 |
| 5 | 0 | 1.1427E-02 | -6.8694E-02 | -2.5018E-01 | 8.6204E-01 | -1.3994E+00 | 1.3450E+00 | -7.8347E-01 |
| 6 | 0 | 6.2586E-02 | -1.0720E-01 | -2.4404E-02 | 2.1611E-01 | -3.1292E-01 | 2.3584E-01 | -9.8846E-02 |
| 7 | 30.692 | -4.6500E-02 | 5.5766E-02 | -1.1126E-01 | 9.6868E-02 | -5.7495E-02 | 2.0869E-02 | -2.6149E-03 |
| 8 | 0 | -8.5027E-02 | -9.4933E-02 | 2.6859E-01 | -3.6063E-01 | 2.8791E-01 | -1.3638E-01 | 3.7811E-02 |
| 9 | 0 | 9.2296E-03 | -1.3691E-01 | 2.0446E-01 | -2.1103E-01 | 1.4442E-01 | -6.0467E-02 | 1.4905E-02 |
| 10 | 0 | 4.7649E-02 | 5.4402E-02 | -1.1683E-01 | 9.4318E-02 | -4.6877E-02 | 1.5301E-02 | -3.1751E-03 |
| 11 | -8.7258 | -1.1365E-02 | 5.1570E-02 | -4.7266E-02 | 2.3069E-02 | -8.3189E-03 | 2.2792E-03 | -4.0988E-04 |
| 12 | 0 | 1.7976E-01 | -1.7608E-01 | 9.8596E-02 | -4.8451E-02 | 1.7728E-02 | -4.2653E-03 | 6.2526E-04 |
| 13 | 0 | 1.5629E-01 | -1.4337E-01 | 5.2184E-02 | -1.1551E-02 | 1.6719E-03 | -1.5712E-04 | 9.0590E-06 |
| 14 | -3.9288 | -5.2502E-02 | -4.7600E-02 | 2.9395E-02 | -7.4807E-03 | 1.1015E-03 | -1.0106E-04 | 5.7294E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 8.4965E-05 | -1.7322E-05 |
| 2 | -7.3056E-02 | 8.3702E-03 |
| 4 | -1.4974E+00 | 2.9043E-01 |
| 5 | 2.5732E-01 | -3.7118E-02 |
| 6 | 2.1962E-02 | -2.0316E-03 |
| 7 | -6.3579E-04 | 1.7803E-04 |
| 8 | -5.7018E-03 | 3.6317E-04 |
| 9 | -1.9974E-03 | 1.1281E-04 |
| 10 | 3.7841E-04 | -1.9752E-05 |
| 11 | 4.0894E-05 | -1.6955E-06 |
| 12 | -5.0221E-05 | 1.6880E-06 |
| 13 | -2.8211E-07 | 3.3807E-09 |
| 14 | -1.8446E-07 | 2.5857E-09 |

| term | surface 15 |
|---|---|
| K | -2.6385 |
| x^4 y^0 | -9.6790E-02 |
| x^2 y^2 | -1.9317E-01 |
| x^0 y^4 | -9.6763E-02 |
| x^6 y^0 | 2.1500E-02 |
| x^4 y^2 | 6.4297E-02 |
| x^2 y^4 | 6.4446E-02 |
| x^0 y^6 | 2.1499E-02 |
| x^8 y^0 | -1.8686E-03 |
| x^6 y^2 | -7.4378E-03 |
| x^4 y^4 | -1.1195E-02 |
| x^2 y^6 | -7.4677E-03 |
| x^0 y^8 | -1.8694E-03 |
| x^10 y^0 | -1.1181E-04 |
| x^8 y^2 | -5.6284E-04 |
| x^6 y^4 | -1.1158E-03 |
| x^4 y^6 | -1.1213E-03 |
| x^2 y^8 | -5.6057E-04 |
| x^0 y^10 | -1.1176E-04 |
| x^12 y^0 | 4.3860E-05 |
| x^10 y^2 | 2.6324E-04 |
| x^8 y^4 | 6.5734E-04 |
| x^6 y^6 | 8.7692E-04 |
| x^4 y^8 | 6.5835E-04 |
| x^2 y^10 | 2.6321E-04 |
| x^0 y^12 | 4.3870E-05 |
| x^14 y^0 | -4.6864E-06 |
| x^12 y^2 | -3.2784E-05 |
| x^10 y^4 | -9.8389E-05 |
| x^8 y^6 | -1.6404E-04 |
| x^6 y^8 | -1.6396E-04 |
| x^4 y^10 | -9.8392E-05 |
| x^2 y^12 | -3.2797E-05 |
| x^0 y^14 | -4.6881E-06 |
| x^16 y^0 | 2.5869E-07 |
| x^14 y^2 | 2.0689E-06 |
| x^12 y^4 | 7.2457E-06 |
| x^10 y^6 | 1.4487E-05 |
| x^8 y^8 | 1.8112E-05 |
| x^6 y^10 | 1.4474E-05 |
| x^4 y^12 | 7.2429E-06 |
| x^2 y^14 | 2.0690E-06 |
| x^0 y^16 | 2.5875E-07 |
| x^18 y^0 | -7.4898E-09 |
| x^16 y^2 | -6.7536E-08 |
| x^14 y^4 | -2.6998E-07 |
| x^12 y^6 | -6.2934E-07 |
| x^10 y^8 | -9.4417E-07 |
| x^8 y^10 | -9.4417E-07 |
| x^6 y^12 | -6.3027E-07 |
| x^4 y^14 | -2.6932E-07 |
| x^2 y^16 | -6.7417E-08 |
| x^0 y^18 | -7.4884E-09 |
| x^20 y^0 | 9.0219E-11 |
| x^18 y^2 | 9.0869E-10 |
| x^16 y^4 | 4.0697E-09 |
| x^14 y^6 | 1.0863E-08 |
| x^12 y^8 | 1.8832E-08 |
| x^10 y^10 | 2.2733E-08 |
| x^8 y^12 | 1.9052E-08 |
| x^6 y^14 | 1.0922E-08 |
| x^4 y^16 | 4.0133E-09 |
| x^2 y^18 | 9.0370E-10 |
| x^0 y^20 | 9.0135E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.393 | mm | 0.0136 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -21.815 | mm | 0.175 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 4.243 | mm | 0.0339 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 536.286 | mm | 4.29 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -13.66 | mm | 0.109 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 4.433 | mm | 0.0355 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -20.559 | mm | 0.164 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -9.989 | mm | 0.0799 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (50.9853, 42.79) deg | 5.2 | mm | 0.104 | printed | tables and text next to them |

## Printed but not compared

- Total length 7.299 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 7.298.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful value** `f_element1`: printed -21.815, calculated -22.08. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element2`: printed 4.243, calculated 4.294. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element3`: printed 536.286, calculated 546.3. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element4`: printed -13.66, calculated -14.17. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element5`: printed 4.433, calculated 4.487. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element6`: printed -20.559, calculated -21.25. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element7`: printed -9.989, calculated -10.08. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `ih_d`: printed 5.2, calculated 4.543. No misprint was found that explains it.
- A second AI has not compared this file yet.
