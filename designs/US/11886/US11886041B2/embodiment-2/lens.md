# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US11886041B2/embodiment-2
- source: US11886041B2
- example: Embodiment 2, tables 4, 5, 6
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by CHANGZHOU RAYTECH OPTRONICS CO., LTD., from the patent "Camera optical lens".
It has 8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The
focal length is 1.8 mm at f/1.8, with a half field of 60 degrees toward the corner of the image. The
free form corrects the distortion of the rectangular image, so x, y and the diagonal are different.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.39), (53.65, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.406 | 0.552 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | 15.423 | 0.749 | air | R2 in the patent |
| 3 | even asphere | 2.007 | 0.303 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 2.671 | 0.429 | air | R4 in the patent |
| 5 | sphere | infinity | -0.082 | air | S1 in the patent, stop |
| 6 | even asphere | 2.655 | 0.511 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -11.174 | 0.074 | air | R6 in the patent |
| 8 | even asphere | -112.028 | 0.472 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.872 | 0.104 | air | R8 in the patent |
| 10 | even asphere | -11.001 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 5.22 | 0.146 | air | R10 in the patent |
| 12 | even asphere | -5.024 | 0.571 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 7.578 | 0.069 | air | R12 in the patent |
| 14 | even asphere | 3.247 | 0.483 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.025 | 0.04 | air | R14 in the patent |
| 16 | even asphere | 1.543 | 0.426 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | even asphere | 0.641 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.253 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.70874 | 7.6513E-02 | 2.0135E-01 | -1.1242E+00 | 4.1815E+00 | -8.7343E+00 | 1.0534E+01 | -6.7877E+00 |
| 4 | 7.7426 | 1.1824E-01 | -1.4774E-01 | 1.1642E+00 | -3.1471E+00 | 4.6805E+00 | -2.6352E+00 | -4.7371E-01 |
| 6 | -2.0431 | 4.6079E-02 | 4.4847E-02 | -1.2899E-01 | 2.8875E-01 | -2.7479E-01 | 0 | 0 |
| 7 | 7.8971 | -1.6248E-01 | -1.8424E-01 | 7.9568E-01 | -1.7893E+00 | 2.7269E+00 | -1.6037E+00 | 0 |
| 8 | -10 | -1.6083E-01 | -1.8895E-01 | 3.1206E-02 | 1.0536E+00 | -2.5144E+00 | 3.0588E+00 | -1.3811E+00 |
| 9 | 1.3072 | -7.1494E-02 | -2.2435E-01 | 4.1929E-01 | -3.1808E-01 | -2.5527E-01 | 1.0955E+00 | -1.4398E+00 |
| 10 | 0.90119 | -2.8583E-01 | -2.9875E-01 | 7.6693E-01 | -1.4770E+00 | 2.8056E+00 | -3.6617E+00 | 2.3290E+00 |
| 11 | -6.7274 | -1.6363E-01 | -8.1857E-02 | 3.5040E-01 | -6.4547E-01 | 8.9739E-01 | -7.1367E-01 | 2.8367E-01 |
| 12 | 0.999 | -1.1145E-01 | 1.9356E-01 | -1.0819E-01 | -5.6115E-01 | 1.3959E+00 | -1.2978E+00 | 5.5629E-01 |
| 13 | -10 | -4.7770E-02 | -1.5281E+00 | 3.0210E+00 | -2.7902E+00 | 9.9073E-01 | 5.1695E-01 | -7.1352E-01 |
| 14 | 2.1136 | 4.7872E-01 | -1.4795E+00 | 2.4914E+00 | -2.6796E+00 | 1.7045E+00 | -5.8601E-01 | 7.5411E-02 |
| 15 | -0.68719 | 8.8583E-01 | -6.3720E-01 | 5.3925E-01 | -7.3733E-01 | 6.9631E-01 | -3.8211E-01 | 1.2064E-01 |
| 16 | -1.4515 | -2.4906E-01 | -3.2352E-01 | 7.8507E-01 | -7.0059E-01 | 3.2748E-01 | -8.1328E-02 | 8.8038E-03 |
| 17 | -3.5884 | -2.0792E-01 | 1.4154E-01 | -6.0877E-02 | 1.3973E-02 | -6.0598E-04 | -5.2024E-04 | 1.3717E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 1.7532E+00 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 7.7674E-01 | 0 |
| 10 | -4.9350E-01 | 0 |
| 11 | -4.4244E-02 | 0 |
| 12 | -9.2551E-02 | 0 |
| 13 | 2.9607E-01 | -4.4685E-02 |
| 14 | 9.1011E-03 | -2.5681E-03 |
| 15 | -2.0454E-02 | 1.4493E-03 |
| 16 | 8.8407E-05 | -6.6287E-05 |
| 17 | -1.4548E-05 | 5.9359E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -22.248 | -8.8973 |
| x^4 y^0 | 8.3136E-02 | 2.9440E-01 |
| x^2 y^2 | 1.6639E-01 | 5.9046E-01 |
| x^0 y^4 | 8.3258E-02 | 2.9502E-01 |
| x^6 y^0 | -4.1376E-02 | -3.1058E-01 |
| x^4 y^2 | -1.2434E-01 | -9.3792E-01 |
| x^2 y^4 | -1.2421E-01 | -9.3654E-01 |
| x^0 y^6 | -4.1498E-02 | -3.1178E-01 |
| x^8 y^0 | 1.7029E-02 | 4.6465E-01 |
| x^6 y^2 | 6.8211E-02 | 1.8668E+00 |
| x^4 y^4 | 1.0226E-01 | 2.7979E+00 |
| x^2 y^6 | 6.8128E-02 | 1.8648E+00 |
| x^0 y^8 | 1.7062E-02 | 4.6504E-01 |
| x^10 y^0 | -5.1819E-03 | -5.7873E-01 |
| x^8 y^2 | -2.5927E-02 | -2.8966E+00 |
| x^6 y^4 | -5.1831E-02 | -5.7906E+00 |
| x^4 y^6 | -5.1814E-02 | -5.7912E+00 |
| x^2 y^8 | -2.5896E-02 | -2.8973E+00 |
| x^0 y^10 | -5.1773E-03 | -5.7808E-01 |
| x^12 y^0 | 1.1240E-03 | 5.3155E-01 |
| x^10 y^2 | 6.7448E-03 | 3.1876E+00 |
| x^8 y^4 | 1.6857E-02 | 7.9601E+00 |
| x^6 y^6 | 2.2477E-02 | 1.0632E+01 |
| x^4 y^8 | 1.6855E-02 | 7.9659E+00 |
| x^2 y^10 | 6.7399E-03 | 3.1913E+00 |
| x^0 y^12 | 1.1223E-03 | 5.3102E-01 |
| x^14 y^0 | -1.6698E-04 | -3.3007E-01 |
| x^12 y^2 | -1.1686E-03 | -2.3096E+00 |
| x^10 y^4 | -3.5063E-03 | -6.9224E+00 |
| x^8 y^6 | -5.8446E-03 | -1.1551E+01 |
| x^6 y^8 | -5.8440E-03 | -1.1550E+01 |
| x^4 y^10 | -3.5062E-03 | -6.9293E+00 |
| x^2 y^12 | -1.1705E-03 | -2.3110E+00 |
| x^0 y^14 | -1.6732E-04 | -3.3002E-01 |
| x^16 y^0 | 1.6078E-05 | 1.3011E-01 |
| x^14 y^2 | 1.2858E-04 | 1.0408E+00 |
| x^12 y^4 | 4.5048E-04 | 3.6436E+00 |
| x^10 y^6 | 9.0016E-04 | 7.2864E+00 |
| x^8 y^8 | 1.1254E-03 | 9.1138E+00 |
| x^6 y^10 | 9.0160E-04 | 7.2852E+00 |
| x^4 y^12 | 4.4943E-04 | 3.6458E+00 |
| x^2 y^14 | 1.2894E-04 | 1.0405E+00 |
| x^0 y^16 | 1.6138E-05 | 1.3019E-01 |
| x^18 y^0 | -9.0537E-07 | -2.9108E-02 |
| x^16 y^2 | -8.1475E-06 | -2.6189E-01 |
| x^14 y^4 | -3.2487E-05 | -1.0443E+00 |
| x^12 y^6 | -7.5878E-05 | -2.4465E+00 |
| x^10 y^8 | -1.1386E-04 | -3.6656E+00 |
| x^8 y^10 | -1.1370E-04 | -3.6610E+00 |
| x^6 y^12 | -7.6055E-05 | -2.4443E+00 |
| x^4 y^14 | -3.2167E-05 | -1.0486E+00 |
| x^2 y^16 | -7.9753E-06 | -2.6235E-01 |
| x^0 y^18 | -8.8810E-07 | -2.9100E-02 |
| x^20 y^0 | 2.2878E-08 | 2.7768E-03 |
| x^18 y^2 | 2.2981E-07 | 2.7767E-02 |
| x^16 y^4 | 9.9604E-07 | 1.2234E-01 |
| x^14 y^6 | 2.7308E-06 | 3.3255E-01 |
| x^12 y^8 | 4.7536E-06 | 5.7981E-01 |
| x^10 y^10 | 5.5863E-06 | 6.9533E-01 |
| x^8 y^12 | 4.8924E-06 | 5.7654E-01 |
| x^6 y^14 | 2.5682E-06 | 3.3324E-01 |
| x^4 y^16 | 1.0117E-06 | 1.2511E-01 |
| x^2 y^18 | 1.9538E-07 | 2.8111E-02 |
| x^0 y^20 | 2.0225E-08 | 2.7532E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.769 | mm | 0.0302 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 10.235 | mm | 0.0819 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 3.98 | mm | 0.0318 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.481 | mm | 0.0278 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.125 | mm | 0.041 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -5.444 | mm | 0.0436 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.486 | mm | 0.0119 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.2 | mm | 0.051 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.39) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.65, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.15 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.15.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent's text labels some columns of the XY table with wrong powers (x^3 y^4 where x^2 y^4
  belongs). The columns follow the regular order of the powers, so the terms were taken in that
  order.
- The stop lies 0.082 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 10.34), `f_element5` (calculated -5.175): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
