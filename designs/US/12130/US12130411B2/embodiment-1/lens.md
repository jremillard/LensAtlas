# Miniature camera lens with freeform surfaces, 6 elements, 4.24 mm, f/1.85

- lens: US12130411B2/embodiment-1
- source: US12130411B2
- example: Embodiment 1, tables 1, 2, 3
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 1.85
- half_field_deg: 42.755
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 16) and 10 even aspheres. The
focal length is 4.24 mm at f/1.85, with a half field of 42.755 degrees toward the corner of the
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
- Entrance pupil diameter 2.292.
- Fields, field angle in deg as (x, y): (0, 0), (0, 29.215), (36.89, 0), (36.4882, 29.0185).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2.226 | 0.648 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | -93.674 | 0.016 | air | R2 in the patent |
| 3 | sphere | infinity | 0.044 | air | S1 in the patent, stop |
| 4 | even asphere | 4.648 | 0.27 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 5 | even asphere | 2.517 | 0.509 | air | R4 in the patent |
| 6 | even asphere | 75.143 | 0.35 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | 12.613 | 0.148 | air | R6 in the patent |
| 8 | even asphere | 3.354 | 0.3 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 2.932 | 0.266 | air | R8 in the patent |
| 10 | even asphere | 38.025 | 1.22 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -1.27 | 0.44 | air | R10 in the patent |
| 12 | XY polynomial | -10.334 | 0.47 | 1.5438 / 56.03 | R11 in the patent, element 6 |
| 13 | XY polynomial | 1.459 | 0.5 | air | R12 in the patent |
| 14 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R13 in the patent |
| 15 | sphere | infinity | 0.412 | air | R14 in the patent, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.44757 | 3.0186E-03 | -1.3936E-04 | -2.7618E-03 | 5.8599E-04 | -8.7617E-04 | 0 | 0 |
| 2 | 90 | 2.8481E-02 | -3.5095E-02 | 2.0629E-02 | -9.3657E-03 | 1.5437E-03 | 0 | 0 |
| 4 | 5.1623 | 4.3237E-03 | -1.8513E-02 | 2.4913E-02 | -1.4074E-02 | 5.4946E-03 | 0 | 0 |
| 5 | -2.4898 | -4.4626E-03 | 4.0686E-02 | -9.8225E-02 | 1.6630E-01 | -1.3883E-01 | 4.7262E-02 | 0 |
| 6 | 85 | -7.0048E-02 | 2.4054E-01 | -1.0608E+00 | 2.5141E+00 | -3.7299E+00 | 3.3421E+00 | -1.6677E+00 |
| 7 | 67.566 | -2.3893E-01 | 6.0093E-01 | -1.4289E+00 | 2.1794E+00 | -2.2101E+00 | 1.4044E+00 | -5.0758E-01 |
| 8 | -29.467 | -3.0919E-01 | 5.7420E-01 | -1.0264E+00 | 1.2258E+00 | -9.7780E-01 | 4.8658E-01 | -1.3765E-01 |
| 9 | -20.055 | -2.2389E-01 | 3.3790E-01 | -4.7893E-01 | 4.7495E-01 | -3.2712E-01 | 1.5049E-01 | -4.3516E-02 |
| 10 | -81.565 | -8.1579E-02 | 8.3933E-02 | -8.4628E-02 | 6.5508E-02 | -3.6108E-02 | 1.3282E-02 | -3.0172E-03 |
| 11 | -2.3912 | 7.6652E-03 | -4.6636E-02 | 4.7182E-02 | -3.0701E-02 | 1.3675E-02 | -3.7346E-03 | 5.9076E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 3.5550E-01 | 0 |
| 7 | 8.0022E-02 | 0 |
| 8 | 1.9444E-02 | -1.0417E-03 |
| 9 | 7.1511E-03 | -5.1175E-04 |
| 10 | 3.7885E-04 | -2.0065E-05 |
| 11 | -4.9818E-05 | 1.7365E-06 |

| term | surface 12 | surface 13 |
|---|---|---|
| K | -9.617 | -6.5924 |
| x^4 y^0 | -5.8862E-02 | -3.9116E-02 |
| x^2 y^2 | -1.1775E-01 | -7.7335E-02 |
| x^0 y^4 | -5.9092E-02 | -3.8862E-02 |
| x^6 y^0 | 1.1249E-02 | 9.5725E-03 |
| x^4 y^2 | 3.3853E-02 | 2.8634E-02 |
| x^2 y^4 | 3.3819E-02 | 2.8342E-02 |
| x^0 y^6 | 1.1276E-02 | 9.4631E-03 |
| x^8 y^0 | -1.1834E-04 | -1.6955E-03 |
| x^6 y^2 | -4.8832E-04 | -6.7700E-03 |
| x^4 y^4 | -6.9863E-04 | -1.0144E-02 |
| x^2 y^6 | -5.1125E-04 | -6.7290E-03 |
| x^0 y^8 | -1.1743E-04 | -1.6920E-03 |
| x^10 y^0 | -1.8618E-04 | 1.6759E-04 |
| x^8 y^2 | -9.3370E-04 | 8.3716E-04 |
| x^6 y^4 | -1.8699E-03 | 1.6792E-03 |
| x^4 y^6 | -1.8668E-03 | 1.6743E-03 |
| x^2 y^8 | -9.3383E-04 | 8.3664E-04 |
| x^0 y^10 | -1.8730E-04 | 1.6854E-04 |
| x^12 y^0 | 2.4714E-05 | -8.7835E-06 |
| x^10 y^2 | 1.4824E-04 | -5.2702E-05 |
| x^8 y^4 | 3.7001E-04 | -1.3152E-04 |
| x^6 y^6 | 4.9397E-04 | -1.7676E-04 |
| x^4 y^8 | 3.7122E-04 | -1.3114E-04 |
| x^2 y^10 | 1.4866E-04 | -5.3760E-05 |
| x^0 y^12 | 2.4813E-05 | -8.7305E-06 |
| x^14 y^0 | -1.3452E-06 | 1.7078E-07 |
| x^12 y^2 | -9.4064E-06 | 1.1931E-06 |
| x^10 y^4 | -2.8218E-05 | 3.6251E-06 |
| x^8 y^6 | -4.7015E-05 | 5.7723E-06 |
| x^6 y^8 | -4.7031E-05 | 6.1967E-06 |
| x^4 y^10 | -2.8087E-05 | 3.5694E-06 |
| x^2 y^12 | -9.3700E-06 | 1.1386E-06 |
| x^0 y^14 | -1.3724E-06 | 1.3185E-07 |
| x^16 y^0 | 2.8021E-08 | 1.7335E-09 |
| x^14 y^2 | 2.2171E-07 | 1.2268E-08 |
| x^12 y^4 | 7.8599E-07 | 3.2492E-08 |
| x^10 y^6 | 1.5730E-06 | 9.0185E-08 |
| x^8 y^8 | 1.9506E-06 | 1.0507E-07 |
| x^6 y^10 | 1.5374E-06 | 7.7009E-08 |
| x^4 y^12 | 7.8301E-07 | 2.3876E-08 |
| x^2 y^14 | 2.1527E-07 | 4.5105E-08 |
| x^0 y^16 | 2.9088E-08 | 3.7453E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.987 | mm | 0.0319 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -8.404 | mm | 0.0672 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -27.778 | mm | 0.222 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -47.617 | mm | 0.381 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 2.272 | mm | 0.0182 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.309 | mm | 0.0185 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 29.215) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (36.89, 0) deg | 3.2 | mm | 0.064 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (36.4882, 29.0185) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful values** `f_element2` (calculated -8.51), `f_element4` (calculated -48.11): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.5461 µm, estimated from the Abbe numbers, all of these
  agree.
- **Doubtful value** `ih_d`: printed 4, calculated 4.091. No misprint was found that explains it.
- A second AI compared the numbers with the source and found no mistake.
