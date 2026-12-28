# Wide-angle lens with freeform surfaces, 7 elements, 3.523 mm, f/2.24

- lens: US12001081B2/embodiment-2
- source: US12001081B2
- example: Embodiment 2, tables 5, 6, 7, 8
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.523
- f_number: 2.24
- half_field_deg: 56.15
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Changzhou Raytech Optronics Co., Ltd., from the patent "Camera optical lens".
It has 7 elements with one freeform surface (XY polynomial up to order 20) and 13 even aspheres. The
focal length is 3.523 mm at f/2.24, with a half field of 56.15 degrees toward the corner of the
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
- Entrance pupil diameter 1.5728.
- Fields, field angle in deg as (x, y): (0, 0), (50.0241, 41.8152).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | infinity | 0.445 | 1.535 / 55.69 | S1 in the patent, element 1 |
| 2 | even asphere | 29.4411 | 0.786 | air | S2 in the patent |
| 3 | sphere | infinity | 0.127 | air | STOP in the patent, stop |
| 4 | even asphere | 32.9251 | 0.72 | 1.544 / 56.03 | S3 in the patent, element 2 |
| 5 | even asphere | -2.342 | 0.03 | air | S4 in the patent |
| 6 | even asphere | -7.2447 | 0.559 | 1.535 / 55.69 | S5 in the patent, element 3 |
| 7 | even asphere | -9.5194 | 0.377 | air | S6 in the patent |
| 8 | even asphere | -5.3404 | 0.35 | 1.67 / 19.39 | S7 in the patent, element 4 |
| 9 | even asphere | -111.8212 | 0.198 | air | S8 in the patent |
| 10 | even asphere | infinity | 0.812 | 1.544 / 56.03 | S9 in the patent, element 5 |
| 11 | even asphere | -2.13631 | 0.063 | air | S10 in the patent |
| 12 | even asphere | 6.2985 | 0.57 | 1.67 / 19.39 | S11 in the patent, element 6 |
| 13 | even asphere | 3.32395 | 0.298 | air | S12 in the patent |
| 14 | even asphere | 1.09973 | 0.481 | 1.615 / 25.94 | S13 in the patent, element 7 |
| 15 | XY polynomial | 0.82171 | 0.878 | air | S14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.517 / 64.2 | S15 in the patent |
| 17 | sphere | infinity | 0.293 | air | S16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.6075E-02 | -2.0086E-02 | 2.2385E-02 | -2.0581E-02 | 1.2400E-02 | -4.2622E-03 | 7.2283E-04 |
| 2 | 0 | 8.3985E-02 | -4.0851E-02 | 9.9633E-02 | -2.0912E-01 | 2.8263E-01 | -2.2878E-01 | 1.0864E-01 |
| 4 | 0 | -5.3025E-02 | 7.0109E-02 | -5.8243E-01 | 1.9787E+00 | -4.1576E+00 | 5.0585E+00 | -3.2519E+00 |
| 5 | 0 | 8.6654E-02 | -3.9504E-01 | 6.3906E-01 | -9.3717E-01 | 1.3058E+00 | -1.4905E+00 | 1.1282E+00 |
| 6 | 0 | 1.4149E-01 | -4.6254E-01 | 8.3140E-01 | -1.1872E+00 | 1.2656E+00 | -9.4054E-01 | 4.4654E-01 |
| 7 | 30.87 | -2.4966E-02 | 1.0290E-02 | -5.3788E-02 | 3.7773E-02 | -2.2784E-02 | 1.4694E-02 | -6.3817E-03 |
| 8 | 0 | -6.5390E-02 | -1.6719E-01 | 4.4475E-01 | -6.0977E-01 | 5.0216E-01 | -2.5036E-01 | 7.4822E-02 |
| 9 | 0 | -9.7575E-03 | -1.9499E-01 | 3.7241E-01 | -4.1993E-01 | 2.9581E-01 | -1.2805E-01 | 3.3179E-02 |
| 10 | 0 | 2.2421E-02 | 5.9868E-02 | -1.0416E-01 | 7.9129E-02 | -3.8935E-02 | 1.3030E-02 | -2.8078E-03 |
| 11 | -8.8492 | -3.4818E-02 | 1.1235E-01 | -1.4132E-01 | 1.0029E-01 | -4.6015E-02 | 1.3567E-02 | -2.4332E-03 |
| 12 | 0 | 1.7437E-01 | -1.8602E-01 | 1.1553E-01 | -6.0589E-02 | 2.2964E-02 | -5.6748E-03 | 8.4534E-04 |
| 13 | 0 | 8.8210E-02 | -9.2945E-02 | 3.2065E-02 | -6.5741E-03 | 8.7532E-04 | -7.3454E-05 | 3.4226E-06 |
| 14 | -3.7947 | -8.0559E-02 | -2.7214E-02 | 2.1120E-02 | -5.3738E-03 | 7.5729E-04 | -6.5082E-05 | 3.4029E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.6540E-05 | -4.9172E-06 |
| 2 | -2.7715E-02 | 2.8992E-03 |
| 4 | 7.2605E-01 | 1.0914E-01 |
| 5 | -4.8259E-01 | 8.7589E-02 |
| 6 | -1.1832E-01 | 1.3126E-02 |
| 7 | 1.4176E-03 | -9.2427E-05 |
| 8 | -1.2463E-02 | 8.9649E-04 |
| 9 | -4.7380E-03 | 2.8758E-04 |
| 10 | 3.4640E-04 | -1.8561E-05 |
| 11 | 2.3972E-04 | -9.9326E-06 |
| 12 | -6.7376E-05 | 2.1534E-06 |
| 13 | -5.9375E-08 | -5.4397E-10 |
| 14 | -9.9684E-08 | 1.2549E-09 |

| term | surface 15 |
|---|---|
| K | -2.9775 |
| x^4 y^0 | -9.3301E-02 |
| x^2 y^2 | -1.8656E-01 |
| x^0 y^4 | -9.3165E-02 |
| x^6 y^0 | 2.1300E-02 |
| x^4 y^2 | 6.3872E-02 |
| x^2 y^4 | 6.3893E-02 |
| x^0 y^6 | 2.1267E-02 |
| x^8 y^0 | -1.8714E-03 |
| x^6 y^2 | -7.4818E-03 |
| x^4 y^4 | -1.1238E-02 |
| x^2 y^6 | -7.4832E-03 |
| x^0 y^8 | -1.8689E-03 |
| x^10 y^0 | -1.1172E-04 |
| x^8 y^2 | -5.5928E-04 |
| x^6 y^4 | -1.1147E-03 |
| x^4 y^6 | -1.1167E-03 |
| x^2 y^8 | -5.5789E-04 |
| x^0 y^10 | -1.1165E-04 |
| x^12 y^0 | 4.3867E-05 |
| x^10 y^2 | 2.6324E-04 |
| x^8 y^4 | 6.5780E-04 |
| x^6 y^6 | 8.7722E-04 |
| x^4 y^8 | 6.5813E-04 |
| x^2 y^10 | 2.6298E-04 |
| x^0 y^12 | 4.3865E-05 |
| x^14 y^0 | -4.6855E-06 |
| x^12 y^2 | -3.2794E-05 |
| x^10 y^4 | -9.8405E-05 |
| x^8 y^6 | -1.6398E-04 |
| x^6 y^8 | -1.6404E-04 |
| x^4 y^10 | -9.8397E-05 |
| x^2 y^12 | -3.2791E-05 |
| x^0 y^14 | -4.6870E-06 |
| x^16 y^0 | 2.5865E-07 |
| x^14 y^2 | 2.0691E-06 |
| x^12 y^4 | 7.2428E-06 |
| x^10 y^6 | 1.4486E-05 |
| x^8 y^8 | 1.8109E-05 |
| x^6 y^10 | 1.4481E-05 |
| x^4 y^12 | 7.2469E-06 |
| x^2 y^14 | 2.0689E-06 |
| x^0 y^16 | 2.5873E-07 |
| x^18 y^0 | -7.4903E-09 |
| x^16 y^2 | -6.7460E-08 |
| x^14 y^4 | -2.6960E-07 |
| x^12 y^6 | -6.2929E-07 |
| x^10 y^8 | -9.4356E-07 |
| x^8 y^10 | -9.4386E-07 |
| x^6 y^12 | -6.2822E-07 |
| x^4 y^14 | -2.7034E-07 |
| x^2 y^16 | -6.7293E-08 |
| x^0 y^18 | -7.4897E-09 |
| x^20 y^0 | 9.0272E-11 |
| x^18 y^2 | 9.0526E-10 |
| x^16 y^4 | 4.0605E-09 |
| x^14 y^6 | 1.0831E-08 |
| x^12 y^8 | 1.8955E-08 |
| x^10 y^10 | 2.2700E-08 |
| x^8 y^12 | 1.8996E-08 |
| x^6 y^14 | 1.0769E-08 |
| x^4 y^16 | 1.0769E-08 |
| x^2 y^18 | 8.9739E-10 |
| x^0 y^20 | 9.0211E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.523 | mm | 0.0141 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -54.385 | mm | 0.435 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 4 | mm | 0.51 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -61.3 | mm | 0.49 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -8.08 | mm | 0.0646 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 3.88 | mm | 0.031 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -10.991 | mm | 0.0879 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -15.614 | mm | 0.125 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (50.0241, 41.8152) deg | 5.2 | mm | 0.104 | printed | tables and text next to them |

## Printed but not compared

- Total length 7.205 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 7.197.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- Surface S14: the coefficient of x^4 y^16 repeats that of x^6 y^14 (1.0769E-08). Its neighbors
  suggest a value near 4.1E-09. The printed value was kept.
- **Doubtful value** `f_element1`: printed -54.385, calculated -55.03. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element3`: printed -61.3, calculated -61.98. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element4`: printed -8.08, calculated -8.382. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element5`: printed 3.88, calculated 3.927. The rounding of the printed radii
  and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element6`: printed -10.991, calculated -11.38. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `ih_d`: with the printed numbers the chief ray cannot be traced to the full
  field; it is lost at 86% of it. No misprint was found that explains it.
- A second AI has not compared this file yet.
