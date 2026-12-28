# Miniature camera lens with freeform surfaces, 5 elements, 8.85 mm, f/2.23

- lens: US11803031B2/embodiment-3
- source: US11803031B2
- example: Embodiment 3, tables 7, 8, 9
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.85
- f_number: 2.23
- half_field_deg: 13.96
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 18) and 8 even aspheres. The
focal length is 8.85 mm at f/2.23, with a half field of 13.96 degrees toward the corner of the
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
- Entrance pupil diameter 3.969.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.48), (11.245, 0), (11.2476, 8.4832).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.904 | air | S1 in the patent, stop |
| 2 | even asphere | 2.435 | 1.836 | 1.5438 / 56.03 | R1 in the patent, element 1 |
| 3 | even asphere | -6.23 | 0.21 | air | R2 in the patent |
| 4 | XY polynomial | -8.788 | 0.287 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | XY polynomial | 4.396 | 1.118 | air | R4 in the patent |
| 6 | even asphere | 192.589 | 0.43 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -5.242 | 0.05 | air | R6 in the patent |
| 8 | even asphere | 55.556 | 0.25 | 1.5438 / 56.03 | R7 in the patent, element 4 |
| 9 | even asphere | 2.672 | 1.958 | air | R8 in the patent |
| 10 | even asphere | -7.918 | 0.621 | 1.5346 / 55.69 | R9 in the patent, element 5 |
| 11 | even asphere | -43.272 | 0.5 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.34 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.072105 | -2.1686E-04 | 3.6395E-04 | -9.9837E-04 | 9.0683E-04 | -4.2019E-04 | 9.2773E-05 | -8.0567E-06 |
| 3 | 7.9852 | 5.1389E-03 | 7.8087E-03 | -3.8963E-03 | 2.2819E-03 | -1.1148E-03 | 2.9082E-04 | -2.8835E-05 |
| 6 | -37 | -2.2640E-02 | -4.8816E-02 | 4.6764E-03 | 3.5422E-02 | -3.8609E-02 | 1.5857E-02 | -2.1749E-03 |
| 7 | 1.1341 | -6.5332E-02 | 5.8551E-02 | -5.3421E-02 | 1.4859E-02 | 2.6033E-03 | -2.3829E-03 | 4.3833E-04 |
| 8 | -10 | -8.5120E-02 | 2.3439E-01 | -1.8719E-01 | 2.1065E-02 | 5.6864E-02 | -3.9107E-02 | 1.0953E-02 |
| 9 | -2.8318 | 1.2828E-02 | 1.1525E-01 | -1.0062E-01 | 2.1362E-02 | 1.5754E-02 | -9.9609E-03 | 1.5966E-03 |
| 10 | 3.1923 | -3.9132E-02 | 2.4821E-02 | -1.6840E-02 | 9.9088E-03 | -3.9191E-03 | 9.3097E-04 | -1.1721E-04 |
| 11 | -7.681 | -6.0160E-02 | 2.1019E-02 | -1.0187E-02 | 2.8439E-03 | 5.7136E-05 | -3.7343E-04 | 1.3282E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -1.2386E-03 | 0 |
| 9 | 0 | 0 |
| 10 | 6.0346E-06 | 0 |
| 11 | -2.0928E-05 | 1.3204E-06 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | 9.988 | 4.932 |
| x^4 y^0 | -4.0723E-02 | -4.6764E-02 |
| x^2 y^2 | -8.1801E-02 | -9.4015E-02 |
| x^0 y^4 | -4.0851E-02 | -4.6897E-02 |
| x^6 y^0 | 3.8458E-02 | 3.5527E-02 |
| x^4 y^2 | 1.1569E-01 | 1.0780E-01 |
| x^2 y^4 | 1.1609E-01 | 1.0779E-01 |
| x^0 y^6 | 3.8607E-02 | 3.5752E-02 |
| x^8 y^0 | 4.3984E-03 | 1.4994E-03 |
| x^6 y^2 | 1.8213E-02 | 5.3294E-03 |
| x^4 y^4 | 2.6487E-02 | 6.8499E-03 |
| x^2 y^6 | 1.7576E-02 | 5.3665E-03 |
| x^0 y^8 | 4.4554E-03 | 1.5448E-03 |
| x^10 y^0 | -2.7078E-02 | -2.1639E-02 |
| x^8 y^2 | -1.3626E-01 | -1.0891E-01 |
| x^6 y^4 | -2.7201E-01 | -2.1493E-01 |
| x^4 y^6 | -2.7188E-01 | -2.1759E-01 |
| x^2 y^8 | -1.3603E-01 | -1.0853E-01 |
| x^0 y^10 | -2.7214E-02 | -2.1983E-02 |
| x^12 y^0 | 2.2107E-02 | 1.9113E-02 |
| x^10 y^2 | 1.3278E-01 | 1.1511E-01 |
| x^8 y^4 | 3.3206E-01 | 2.8779E-01 |
| x^6 y^6 | 4.4268E-01 | 3.8601E-01 |
| x^4 y^8 | 3.3196E-01 | 2.8716E-01 |
| x^2 y^10 | 1.3291E-01 | 1.1513E-01 |
| x^0 y^12 | 2.2131E-02 | 1.9243E-02 |
| x^14 y^0 | -9.1134E-03 | -7.6712E-03 |
| x^12 y^2 | -6.3571E-02 | -5.3284E-02 |
| x^10 y^4 | -1.9083E-01 | -1.6319E-01 |
| x^8 y^6 | -3.1793E-01 | -2.6939E-01 |
| x^6 y^8 | -3.1817E-01 | -2.7369E-01 |
| x^4 y^10 | -1.9085E-01 | -1.5796E-01 |
| x^2 y^12 | -6.3614E-02 | -5.3867E-02 |
| x^0 y^14 | -9.0837E-03 | -7.5706E-03 |
| x^16 y^0 | 1.9702E-03 | 1.2727E-03 |
| x^14 y^2 | 1.5663E-02 | 9.9605E-03 |
| x^12 y^4 | 5.4726E-02 | 3.6271E-02 |
| x^10 y^6 | 1.0957E-01 | 7.1425E-02 |
| x^8 y^8 | 1.3685E-01 | 9.0340E-02 |
| x^6 y^10 | 1.0962E-01 | 7.2000E-02 |
| x^4 y^12 | 5.4853E-02 | 3.4089E-02 |
| x^2 y^14 | 1.5619E-02 | 1.0195E-02 |
| x^0 y^16 | 1.9581E-03 | 1.2227E-03 |
| x^18 y^0 | -1.7683E-04 | 0 |
| x^16 y^2 | -1.5812E-03 | 0 |
| x^14 y^4 | -6.2825E-03 | 0 |
| x^12 y^6 | -1.4704E-02 | 0 |
| x^10 y^8 | -2.2028E-02 | 0 |
| x^8 y^10 | -2.2019E-02 | 0 |
| x^6 y^12 | -1.4721E-02 | 0 |
| x^4 y^14 | -6.3240E-03 | 0 |
| x^2 y^16 | -1.5662E-03 | 0 |
| x^0 y^18 | -1.7581E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.85 | mm | 0.0354 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.468 | mm | 0.0277 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -4.357 | mm | 0.0349 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 7.66 | mm | 0.0613 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -5.153 | mm | 0.0412 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -18.182 | mm | 0.145 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 8.48) deg | 1.32 | mm | 0.0264 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (11.245, 0) deg | 1.76 | mm | 0.0352 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (11.2476, 8.4832) deg | 2.2 | mm | 0.044 | printed | tables and text next to them |

## Printed but not compared

- Total length 7.81 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 7.81.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.904 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -4.395), `f_element3` (calculated 7.727): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source. What it found is corrected here: the missing
  focal length of element 1.
