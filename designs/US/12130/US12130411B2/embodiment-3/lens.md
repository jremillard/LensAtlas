# Miniature camera lens with freeform surfaces, 6 elements, 4.182 mm, f/1.85

- lens: US12130411B2/embodiment-3
- source: US12130411B2
- example: Embodiment 3, tables 7, 8, 9
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.182
- f_number: 1.85
- half_field_deg: 41.465
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 20) and 10 even aspheres. The
focal length is 4.182 mm at f/1.85, with a half field of 41.465 degrees toward the corner of the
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
- Stop: surface 1.
- Entrance pupil diameter 2.261.
- Fields, field angle in deg as (x, y): (0, 0), (0, 30.455), (35.2, 0), (34.1698, 29.4964).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.343 | air | S1 in the patent, stop |
| 2 | even asphere | 1.753 | 0.707 | 1.5357 / 74.64 | R1 in the patent, element 1 |
| 3 | even asphere | 4.645 | 0.145 | air | R2 in the patent |
| 4 | even asphere | 7.442 | 0.209 | 1.67 / 19.39 | R3 in the patent, element 2 |
| 5 | even asphere | 5.243 | 0.296 | air | R4 in the patent |
| 6 | even asphere | -59.1 | 0.434 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -86.897 | 0.133 | air | R6 in the patent |
| 8 | even asphere | 3.589 | 0.226 | 1.6153 / 25.94 | R7 in the patent, element 4 |
| 9 | even asphere | 3.106 | 0.37 | air | R8 in the patent |
| 10 | even asphere | 6.053 | 0.819 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -2.065 | 0.472 | air | R10 in the patent |
| 12 | XY polynomial | -3.559 | 0.461 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | XY polynomial | 2.048 | 0.469 | air | R12 in the patent |
| 14 | sphere | infinity | 0.11 | 1.5168 / 64.17 | R13 in the patent |
| 15 | sphere | infinity | 0.317 | air | R14 in the patent, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20349 | 8.1332E-03 | 5.8542E-03 | -2.4572E-02 | 8.1520E-02 | -1.4300E-01 | 1.4800E-01 | -8.9734E-02 |
| 3 | 8.9833 | -6.4829E-02 | 6.9381E-02 | -1.3464E-01 | 8.8492E-03 | 4.3487E-01 | -8.1176E-01 | 6.9464E-01 |
| 4 | -18.985 | -9.3331E-02 | 4.3861E-02 | 1.0555E-01 | -4.1339E-01 | 9.3534E-01 | -1.1916E+00 | 8.5474E-01 |
| 5 | 20.753 | -8.0390E-02 | 1.1165E-02 | 2.3721E-01 | -1.1162E+00 | 3.4342E+00 | -6.4392E+00 | 7.0787E+00 |
| 6 | 2793 | -6.7414E-02 | 1.2354E-01 | -8.1848E-01 | 2.1816E+00 | -3.1049E+00 | 1.6609E+00 | 1.0014E+00 |
| 7 | 3140.9 | -1.8112E-01 | 2.6067E-01 | -5.1535E-01 | 6.0163E-01 | -3.2327E-01 | -2.5271E-01 | 5.5820E-01 |
| 8 | -69.014 | -2.8258E-01 | 1.5999E-01 | 1.7127E-01 | -8.5374E-01 | 1.4382E+00 | -1.3356E+00 | 7.3115E-01 |
| 9 | -49.615 | -1.8365E-01 | -1.2802E-02 | 2.5221E-01 | -4.4075E-01 | 4.2614E-01 | -2.3602E-01 | 7.4238E-02 |
| 10 | -57.122 | 1.3410E-02 | -5.0185E-02 | 6.6289E-02 | -6.1844E-02 | 3.5986E-02 | -1.3122E-02 | 2.8217E-03 |
| 11 | -1.1673 | 8.0290E-02 | -6.3126E-02 | 7.2285E-02 | -5.1567E-02 | 2.2604E-02 | -6.4549E-03 | 1.1708E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.9329E-02 | -4.0112E-03 |
| 3 | -2.9396E-01 | 4.8682E-02 |
| 4 | -3.1891E-01 | 4.7249E-02 |
| 5 | -4.2104E+00 | 1.0487E+00 |
| 6 | -1.7105E+00 | 6.2373E-01 |
| 7 | -3.5751E-01 | 8.2119E-02 |
| 8 | -2.2219E-01 | 2.8793E-02 |
| 9 | -1.2393E-02 | 8.5538E-04 |
| 10 | -3.2549E-04 | 1.5958E-05 |
| 11 | -1.2199E-04 | 5.5374E-06 |

| term | surface 12 | surface 13 |
|---|---|---|
| K | -0.25299 | -10.931 |
| x^4 y^0 | -1.4527E-01 | -9.0926E-02 |
| x^2 y^2 | -2.9058E-01 | -1.8249E-01 |
| x^0 y^4 | -1.4517E-01 | -9.0963E-02 |
| x^6 y^0 | 7.9207E-02 | 5.3570E-02 |
| x^4 y^2 | 2.3796E-01 | 1.6096E-01 |
| x^2 y^4 | 2.3762E-01 | 1.6084E-01 |
| x^0 y^6 | 7.9295E-02 | 5.3613E-02 |
| x^8 y^0 | -2.3776E-02 | -2.4890E-02 |
| x^6 y^2 | -9.5398E-02 | -9.9497E-02 |
| x^4 y^4 | -1.4287E-01 | -1.4934E-01 |
| x^2 y^6 | -9.5358E-02 | -9.9499E-02 |
| x^0 y^8 | -2.3853E-02 | -2.4898E-02 |
| x^10 y^0 | 5.1734E-03 | 8.1654E-03 |
| x^8 y^2 | 2.5903E-02 | 4.0805E-02 |
| x^6 y^4 | 5.1780E-02 | 8.1622E-02 |
| x^4 y^6 | 5.1768E-02 | 8.1623E-02 |
| x^2 y^8 | 2.5950E-02 | 4.0811E-02 |
| x^0 y^10 | 5.1796E-03 | 8.1656E-03 |
| x^12 y^0 | -8.1142E-04 | -1.8154E-03 |
| x^10 y^2 | -4.8631E-03 | -1.0895E-02 |
| x^8 y^4 | -1.2192E-02 | -2.7236E-02 |
| x^6 y^6 | -1.6199E-02 | -3.6315E-02 |
| x^4 y^8 | -1.2180E-02 | -2.7237E-02 |
| x^2 y^10 | -4.8679E-03 | -1.0895E-02 |
| x^0 y^12 | -8.1057E-04 | -1.8158E-03 |
| x^14 y^0 | 8.7499E-05 | 2.6078E-04 |
| x^12 y^2 | 6.1461E-04 | 1.8257E-03 |
| x^10 y^4 | 1.8435E-03 | 5.4774E-03 |
| x^8 y^6 | 3.0711E-03 | 9.1287E-03 |
| x^6 y^8 | 3.0725E-03 | 9.1293E-03 |
| x^4 y^10 | 1.8435E-03 | 5.4774E-03 |
| x^2 y^12 | 6.1472E-04 | 1.8259E-03 |
| x^0 y^14 | 8.7605E-05 | 2.6081E-04 |
| x^16 y^0 | -6.1502E-06 | -2.2867E-05 |
| x^14 y^2 | -4.9388E-05 | -1.8286E-04 |
| x^12 y^4 | -1.7194E-04 | -6.4009E-04 |
| x^10 y^6 | -3.4516E-04 | -1.2802E-03 |
| x^8 y^8 | -4.3265E-04 | -1.6002E-03 |
| x^6 y^10 | -3.4486E-04 | -1.2802E-03 |
| x^4 y^12 | -1.7350E-04 | -6.4010E-04 |
| x^2 y^14 | -4.9453E-05 | -1.8290E-04 |
| x^0 y^16 | -6.1828E-06 | -2.2864E-05 |
| x^18 y^0 | 2.5693E-07 | 1.1065E-06 |
| x^16 y^2 | 2.2899E-06 | 9.9627E-06 |
| x^14 y^4 | 9.0896E-06 | 3.9841E-05 |
| x^12 y^6 | 2.1293E-05 | 9.2961E-05 |
| x^10 y^8 | 3.1998E-05 | 1.3943E-04 |
| x^8 y^10 | 3.1983E-05 | 1.3943E-04 |
| x^6 y^12 | 2.1501E-05 | 9.2967E-05 |
| x^4 y^14 | 9.1441E-06 | 3.9843E-05 |
| x^2 y^16 | 2.2935E-06 | 9.9625E-06 |
| x^0 y^18 | 2.5629E-07 | 1.1066E-06 |
| x^20 y^0 | -4.5007E-09 | -2.2551E-08 |
| x^18 y^2 | -5.0707E-08 | -2.2665E-07 |
| x^16 y^4 | -2.1197E-07 | -1.0193E-06 |
| x^14 y^6 | -5.7303E-07 | -2.7153E-06 |
| x^12 y^8 | -9.9996E-07 | -4.7520E-06 |
| x^10 y^10 | -1.1580E-06 | -5.7028E-06 |
| x^8 y^12 | -1.0524E-06 | -4.7531E-06 |
| x^6 y^14 | -5.4505E-07 | -2.7161E-06 |
| x^4 y^16 | -2.1765E-07 | -1.0201E-06 |
| x^2 y^18 | -4.5535E-08 | -2.2621E-07 |
| x^0 y^20 | -4.6441E-09 | -2.2621E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.182 | mm | 0.0167 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 4.828 | mm | 0.0386 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -27.22 | mm | 0.218 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -339.803 | mm | 2.72 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -45.332 | mm | 0.363 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 2.921 | mm | 0.0234 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.311 | mm | 0.0185 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 30.455) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (35.2, 0) deg | 3 | mm | 0.06 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (34.1698, 29.4964) deg | 3.905 | mm | 0.0781 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Misprints corrected**: surface 12 (R11 in the patent), x^4 y^8: 1.2180E-02 is printed,
  -1.2180E-02 is used; surface 13 (R12 in the patent), x^8 y^12: 4.7531E-06 is printed, -4.7531E-06
  is used. The signs follow from the neighboring terms, and only with them the light meets the
  corner of the image.
- The patent's text labels some columns of the XY table with wrong powers (x^6 y^1 where x^6 y^14
  belongs). The columns follow the regular order of the powers, so the terms were taken in that
  order.
- The stop lies 0.343 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element2` (calculated -27.53): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.5461 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
