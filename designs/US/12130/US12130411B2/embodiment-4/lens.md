# Miniature camera lens with freeform surfaces, 6 elements, 4.305 mm, f/1.85

- lens: US12130411B2/embodiment-4
- source: US12130411B2
- example: Embodiment 4, tables 10, 11, 12
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.305
- f_number: 1.85
- half_field_deg: 41.505
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 20) and 10 even aspheres. The
focal length is 4.305 mm at f/1.85, with a half field of 41.505 degrees toward the corner of the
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
- Entrance pupil diameter 2.327.
- Fields, field angle in deg as (x, y): (0, 0), (0, 29.685), (34.42, 0), (34.2073, 29.531).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.42 | air | S1 in the patent, stop |
| 2 | even asphere | 1.684 | 0.764 | 1.5357 / 74.64 | R1 in the patent, element 1 |
| 3 | even asphere | 6.238 | 0.161 | air | R2 in the patent |
| 4 | even asphere | -18.029 | 0.21 | 1.67 / 19.39 | R3 in the patent, element 2 |
| 5 | even asphere | 79.374 | 0.313 | air | R4 in the patent |
| 6 | even asphere | -35.334 | 0.337 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | 29.729 | 0.173 | air | R6 in the patent |
| 8 | even asphere | 4.277 | 0.247 | 1.6153 / 25.94 | R7 in the patent, element 4 |
| 9 | even asphere | 3.416 | 0.319 | air | R8 in the patent |
| 10 | XY polynomial | 6.335 | 0.815 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | XY polynomial | -2.05 | 0.434 | air | R10 in the patent |
| 12 | even asphere | -2.885 | 0.453 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | even asphere | 2.404 | 0.468 | air | R12 in the patent |
| 14 | sphere | infinity | 0.11 | 1.5168 / 64.17 | R13 in the patent |
| 15 | sphere | infinity | 0.318 | air | R14 in the patent, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.25137 | 2.1684E-03 | 1.3767E-02 | -3.3038E-02 | 8.1079E-02 | -1.4209E-01 | 1.4795E-01 | -9.0265E-02 |
| 3 | 10.005 | -3.5225E-02 | 4.7189E-02 | -1.2865E-01 | 8.1059E-03 | 4.2902E-01 | -8.1362E-01 | 6.9669E-01 |
| 4 | -775.12 | -1.9127E-02 | 4.0615E-02 | 8.6923E-02 | -4.1961E-01 | 9.4136E-01 | -1.1852E+00 | 8.5697E-01 |
| 5 | 974.82 | 2.0786E-02 | 1.9635E-02 | 2.2202E-01 | -1.1105E+00 | 3.4435E+00 | -6.4390E+00 | 7.0791E+00 |
| 6 | 593 | -8.1644E-02 | 1.2975E-01 | -8.0535E-01 | 2.1739E+00 | -3.1177E+00 | 1.6648E+00 | 1.0110E+00 |
| 7 | 261.18 | -1.7515E-01 | 2.4408E-01 | -5.0304E-01 | 6.0507E-01 | -3.2924E-01 | -2.5477E-01 | 5.6014E-01 |
| 8 | -69.902 | -2.6070E-01 | 1.6137E-01 | 1.6324E-01 | -8.5378E-01 | 1.4387E+00 | -1.3356E+00 | 7.3110E-01 |
| 9 | -49.813 | -1.6838E-01 | -1.5985E-02 | 2.5100E-01 | -4.4077E-01 | 4.2638E-01 | -2.3601E-01 | 7.4231E-02 |
| 12 | -0.80789 | -1.4138E-01 | 7.9482E-02 | -2.3876E-02 | 5.1708E-03 | -8.1031E-04 | 8.7655E-05 | -6.1657E-06 |
| 13 | -15.214 | -9.2112E-02 | 5.3601E-02 | -2.4895E-02 | 8.1607E-03 | -1.8159E-03 | 2.6085E-04 | -2.2862E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.9060E-02 | -3.9283E-03 |
| 3 | -2.9060E-01 | 4.7206E-02 |
| 4 | -3.2071E-01 | 4.6679E-02 |
| 5 | -4.2004E+00 | 1.0464E+00 |
| 6 | -1.6951E+00 | 6.1012E-01 |
| 7 | -3.5537E-01 | 8.1206E-02 |
| 8 | -2.2225E-01 | 2.8843E-02 |
| 9 | -1.2385E-02 | 8.5307E-04 |
| 12 | 2.5496E-07 | -4.7525E-09 |
| 13 | 1.1066E-06 | -2.2625E-08 |

| term | surface 10 | surface 11 |
|---|---|---|
| K | -59.9 | -0.941 |
| x^4 y^0 | 3.8194E-03 | 7.7149E-02 |
| x^2 y^2 | 7.0950E-03 | 1.5381E-01 |
| x^0 y^4 | 3.8557E-03 | 7.7083E-02 |
| x^6 y^0 | -4.7259E-02 | -6.3001E-02 |
| x^4 y^2 | -1.4238E-01 | -1.8944E-01 |
| x^2 y^4 | -1.4233E-01 | -1.8923E-01 |
| x^0 y^6 | -4.7430E-02 | -6.3067E-02 |
| x^8 y^0 | 6.6258E-02 | 7.2959E-02 |
| x^6 y^2 | 2.6560E-01 | 2.9210E-01 |
| x^4 y^4 | 3.9771E-01 | 4.3753E-01 |
| x^2 y^6 | 2.6597E-01 | 2.9222E-01 |
| x^0 y^8 | 6.6325E-02 | 7.2981E-02 |
| x^10 y^0 | -6.1852E-02 | -5.1594E-02 |
| x^8 y^2 | -3.0915E-01 | -2.5790E-01 |
| x^6 y^4 | -6.1835E-01 | -5.1576E-01 |
| x^4 y^6 | -6.1817E-01 | -5.1566E-01 |
| x^2 y^8 | -3.0925E-01 | -2.5798E-01 |
| x^0 y^10 | -6.1835E-02 | -5.1585E-02 |
| x^12 y^0 | 3.6018E-02 | 2.2577E-02 |
| x^10 y^2 | 2.1611E-01 | 1.3545E-01 |
| x^8 y^4 | 5.4024E-01 | 3.3869E-01 |
| x^6 y^6 | 7.2043E-01 | 4.5154E-01 |
| x^4 y^8 | 5.4021E-01 | 3.3870E-01 |
| x^2 y^10 | 2.1609E-01 | 1.3545E-01 |
| x^0 y^12 | 3.6017E-02 | 2.2577E-02 |
| x^14 y^0 | -1.3110E-02 | -6.4529E-03 |
| x^12 y^2 | -9.1779E-02 | -4.5175E-02 |
| x^10 y^4 | -2.7535E-01 | -1.3552E-01 |
| x^8 y^6 | -4.5886E-01 | -2.2587E-01 |
| x^6 y^8 | -4.5896E-01 | -2.2589E-01 |
| x^4 y^10 | -2.7537E-01 | -1.3552E-01 |
| x^2 y^12 | -9.1774E-02 | -4.5172E-02 |
| x^0 y^14 | -1.3112E-02 | -6.4533E-03 |
| x^16 y^0 | 2.8250E-03 | 1.1715E-03 |
| x^14 y^2 | 2.2598E-02 | 9.3718E-03 |
| x^12 y^4 | 7.9091E-02 | 3.2797E-02 |
| x^10 y^6 | 1.5820E-01 | 6.5596E-02 |
| x^8 y^8 | 1.9773E-01 | 8.1990E-02 |
| x^6 y^10 | 1.5813E-01 | 6.5588E-02 |
| x^4 y^12 | 7.9103E-02 | 3.2797E-02 |
| x^2 y^14 | 2.2598E-02 | 9.3724E-03 |
| x^0 y^16 | 2.8247E-03 | 1.1714E-03 |
| x^18 y^0 | -3.2533E-04 | -1.2201E-04 |
| x^16 y^2 | -2.9281E-03 | -1.0979E-03 |
| x^14 y^4 | -1.1713E-02 | -4.3926E-03 |
| x^12 y^6 | -2.7322E-02 | -1.0249E-02 |
| x^10 y^8 | -4.0998E-02 | -1.5375E-02 |
| x^8 y^10 | -4.0996E-02 | -1.5373E-02 |
| x^6 y^12 | -2.7333E-02 | -1.0252E-02 |
| x^4 y^14 | -1.1707E-02 | -4.3920E-03 |
| x^2 y^16 | -2.9286E-03 | -1.0980E-03 |
| x^0 y^18 | -3.2534E-04 | -1.2201E-04 |
| x^20 y^0 | 1.5427E-05 | 5.5208E-06 |
| x^18 y^2 | 1.5429E-04 | 5.5199E-05 |
| x^16 y^4 | 6.9512E-04 | 2.4861E-04 |
| x^14 y^6 | 1.8575E-03 | 6.6405E-04 |
| x^12 y^8 | 3.2445E-03 | 1.1601E-03 |
| x^10 y^10 | 3.8857E-03 | 1.3946E-03 |
| x^8 y^12 | 3.2787E-03 | 1.1620E-03 |
| x^6 y^14 | 1.8511E-03 | 6.6415E-04 |
| x^4 y^16 | 6.9486E-04 | 2.4850E-04 |
| x^2 y^18 | 1.5421E-04 | 5.5183E-05 |
| x^0 y^20 | 1.5455E-05 | 5.5248E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.305 | mm | 0.0172 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 4.054 | mm | 0.0324 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -21.647 | mm | 0.173 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -29.476 | mm | 0.236 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -30.694 | mm | 0.246 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 2.934 | mm | 0.0235 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.328 | mm | 0.0186 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 29.685) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (34.42, 0) deg | 3 | mm | 0.06 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (34.2073, 29.531) deg | 3.905 | mm | 0.0781 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.42 mm behind the vertex of the surface after it, inside its curve. That is why its
  thickness is negative.
- **Doubtful values** `f_element2` (calculated -21.91), `f_element4` (calculated -30.96): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.5461 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
