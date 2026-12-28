# Miniature camera lens with freeform surfaces, 6 elements, 4.132 mm, f/1.85

- lens: US11733482B2/embodiment-3
- source: US11733482B2
- example: Embodiment 3, tables 7, 8, 9
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.132
- f_number: 1.85
- half_field_deg: 42.755
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 20) and 10 even aspheres. The
focal length is 4.132 mm at f/1.85, with a half field of 42.755 degrees toward the corner of the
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
- Entrance pupil diameter 2.233.
- Fields, field angle in deg as (x, y): (0, 0), (0, 30.825), (35.68, 0), (35.3847, 30.6206).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.411 | air | S1 in the patent, stop |
| 2 | XY polynomial | 1.666 | 0.64 | 1.5357 / 74.64 | R1 in the patent, element 1 |
| 3 | XY polynomial | 4.357 | 0.141 | air | R2 in the patent |
| 4 | even asphere | 8.311 | 0.22 | 1.67 / 19.39 | R3 in the patent, element 2 |
| 5 | even asphere | 6.01 | 0.295 | air | R4 in the patent |
| 6 | even asphere | -37.312 | 0.431 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -45.54 | 0.171 | air | R6 in the patent |
| 8 | even asphere | 3.491 | 0.227 | 1.6153 / 25.94 | R7 in the patent, element 4 |
| 9 | even asphere | 2.756 | 0.337 | air | R8 in the patent |
| 10 | even asphere | 6.241 | 0.774 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -2.058 | 0.516 | air | R10 in the patent |
| 12 | even asphere | -3.016 | 0.45 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | even asphere | 2.246 | 0.437 | air | R12 in the patent |
| 14 | sphere | infinity | 0.11 | 1.5168 / 64.17 | R13 in the patent |
| 15 | sphere | infinity | 0.279 | air | R14 in the patent, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 19.373 | -8.2478E-02 | 4.2072E-02 | 9.0164E-02 | -4.1451E-01 | 9.4414E-01 | -1.1869E+00 | 8.5396E-01 |
| 5 | 27.633 | -5.8575E-02 | 1.6042E-02 | 2.2855E-01 | -1.1149E+00 | 3.4382E+00 | -6.4362E+00 | 7.0855E+00 |
| 6 | 729.55 | -6.0902E-02 | 1.1917E-01 | -8.1118E-01 | 2.1829E+00 | -3.1052E+00 | 1.6651E+00 | 1.0014E+00 |
| 7 | 987.53 | -1.7514E-01 | 2.7224E-01 | -5.1938E-01 | 5.9951E-01 | -3.2216E-01 | -2.5114E-01 | 5.5896E-01 |
| 8 | -91.054 | -2.7963E-01 | 1.6030E-01 | 1.7095E-01 | -8.5286E-01 | 1.4375E+00 | -1.3359E+00 | 7.3120E-01 |
| 9 | -43.46 | -1.8150E-01 | -1.0572E-02 | 2.5188E-01 | -4.4083E-01 | 4.2629E-01 | -2.3603E-01 | 7.4228E-02 |
| 10 | -39.985 | 9.2438E-03 | -4.8553E-02 | 6.6453E-02 | -6.1794E-02 | 3.6008E-02 | -1.3117E-02 | 2.8232E-03 |
| 11 | -1.2057 | 7.9827E-02 | -6.4007E-02 | 7.2893E-02 | -5.1586E-02 | 2.2578E-02 | -6.4534E-03 | 1.1714E-03 |
| 12 | -0.77428 | -1.4164E-01 | 7.9410E-02 | -2.3883E-02 | 5.1708E-03 | -8.1021E-04 | 8.7669E-05 | -6.1647E-06 |
| 13 | -13.861 | -9.0573E-02 | 5.3614E-02 | -2.4901E-02 | 8.1601E-03 | -1.8159E-03 | 2.6085E-04 | -2.2862E-05 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -3.2217E-01 | 4.8187E-02 |
| 5 | -4.2043E+00 | 1.0422E+00 |
| 6 | -1.7048E+00 | 6.2131E-01 |
| 7 | -3.5749E-01 | 8.1982E-02 |
| 8 | -2.2217E-01 | 2.8846E-02 |
| 9 | -1.2384E-02 | 8.5372E-04 |
| 10 | -3.2537E-04 | 1.5601E-05 |
| 11 | -1.2200E-04 | 5.5315E-06 |
| 12 | 2.5495E-07 | -4.7810E-09 |
| 13 | 1.1066E-06 | -2.2625E-08 |

| term | surface 2 | surface 3 |
|---|---|---|
| K | -0.043799 | 10.07 |
| x^4 y^0 | 4.0888E-03 | -6.1686E-02 |
| x^2 y^2 | 7.7638E-03 | -1.2365E-01 |
| x^0 y^4 | 4.0032E-03 | -6.1751E-02 |
| x^6 y^0 | 1.0428E-02 | 6.0877E-02 |
| x^4 y^2 | 3.1331E-02 | 1.8396E-01 |
| x^2 y^4 | 3.1039E-02 | 1.8200E-01 |
| x^0 y^6 | 1.0410E-02 | 6.0997E-02 |
| x^8 y^0 | -2.8316E-02 | -1.3616E-01 |
| x^6 y^2 | -1.1254E-01 | -5.4226E-01 |
| x^4 y^4 | -1.6988E-01 | -8.1861E-01 |
| x^2 y^6 | -1.1243E-01 | -5.4329E-01 |
| x^0 y^8 | -2.8298E-02 | -1.3605E-01 |
| x^10 y^0 | 8.0624E-02 | 9.4391E-03 |
| x^8 y^2 | 4.0429E-01 | 4.8857E-02 |
| x^6 y^4 | 8.0607E-01 | 9.0673E-02 |
| x^4 y^6 | 8.0889E-01 | 9.5156E-02 |
| x^2 y^8 | 4.0386E-01 | 4.8071E-02 |
| x^0 y^10 | 8.0643E-02 | 9.4884E-03 |
| x^12 y^0 | -1.4197E-01 | 4.3395E-01 |
| x^10 y^2 | -8.5391E-01 | 2.5996E+00 |
| x^8 y^4 | -2.1402E+00 | 6.5026E+00 |
| x^6 y^6 | -2.8460E+00 | 8.6710E+00 |
| x^4 y^8 | -2.1358E+00 | 6.5138E+00 |
| x^2 y^10 | -8.5415E-01 | 2.5982E+00 |
| x^0 y^12 | -1.4196E-01 | 4.3393E-01 |
| x^14 y^0 | 1.4802E-01 | -8.1395E-01 |
| x^12 y^2 | 1.0402E+00 | -5.7014E+00 |
| x^10 y^4 | 3.1099E+00 | -1.7112E+01 |
| x^8 y^6 | 5.1955E+00 | -2.8488E+01 |
| x^6 y^8 | 5.1938E+00 | -2.8491E+01 |
| x^4 y^10 | 3.1155E+00 | -1.7086E+01 |
| x^2 y^12 | 1.0406E+00 | -5.7030E+00 |
| x^0 y^14 | 1.4801E-01 | -8.1404E-01 |
| x^16 y^0 | -8.9865E-02 | 6.9396E-01 |
| x^14 y^2 | -7.1937E-01 | 5.5490E+00 |
| x^12 y^4 | -2.5205E+00 | 1.9376E+01 |
| x^10 y^6 | -5.0224E+00 | 3.8825E+01 |
| x^8 y^8 | -6.2874E+00 | 4.8634E+01 |
| x^6 y^10 | -5.0298E+00 | 3.8811E+01 |
| x^4 y^12 | -2.5136E+00 | 1.9411E+01 |
| x^2 y^14 | -7.1879E-01 | 5.5478E+00 |
| x^0 y^16 | -8.9898E-02 | 6.9402E-01 |
| x^18 y^0 | 2.9185E-02 | -2.9298E-01 |
| x^16 y^2 | 2.6247E-01 | -2.6294E+00 |
| x^14 y^4 | 1.0468E+00 | -1.0512E+01 |
| x^12 y^6 | 2.4624E+00 | -2.4576E+01 |
| x^10 y^8 | 3.6796E+00 | -3.6822E+01 |
| x^8 y^10 | 3.6705E+00 | -3.6834E+01 |
| x^6 y^12 | 2.4442E+00 | -2.4606E+01 |
| x^4 y^14 | 1.0493E+00 | -1.0492E+01 |
| x^2 y^16 | 2.6268E-01 | -2.6293E+00 |
| x^0 y^18 | 2.9209E-02 | -2.9293E-01 |
| x^20 y^0 | -4.0681E-03 | 4.9352E-02 |
| x^18 y^2 | -4.0272E-02 | 4.9593E-01 |
| x^16 y^4 | -1.8806E-01 | 2.2936E+00 |
| x^14 y^6 | -4.6319E-01 | 5.8783E+00 |
| x^12 y^8 | -8.5261E-01 | 1.0522E+01 |
| x^10 y^10 | -1.0447E+00 | 1.2555E+01 |
| x^8 y^12 | -8.7890E-01 | 1.0501E+01 |
| x^6 y^14 | -4.9428E-01 | 5.8023E+00 |
| x^4 y^16 | -1.9329E-01 | 2.2237E+00 |
| x^2 y^18 | -4.1019E-02 | 4.9827E-01 |
| x^0 y^20 | -4.0493E-03 | 4.9427E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.132 | mm | 0.0165 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 4.632 | mm | 0.0371 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -33.293 | mm | 0.266 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -384.852 | mm | 3.08 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -23.913 | mm | 0.191 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 2.927 | mm | 0.0234 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.286 | mm | 0.0183 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 30.825) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (35.68, 0) deg | 3 | mm | 0.06 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (35.3847, 30.6206) deg | 3.905 | mm | 0.0781 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.411 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f` (calculated 4.149), `f_element2` (calculated -33.69), `f_element4`
  (calculated -24.11): the focal lengths of this patent do not belong to the d line, although the
  table gives indices without naming another line. With the indices at 0.5461 µm, estimated from the
  Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
