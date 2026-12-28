# Wide-angle lens with freeform surfaces, 7 elements, 1.816 mm, f/1.85

- lens: US12001080B2/embodiment-2
- source: US12001080B2
- example: Embodiment 2, tables 4, 5, 6
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.816
- f_number: 1.85
- half_field_deg: 60.615
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
7 elements with 2 freeform surfaces (XY polynomials up to order 16) and 12 even aspheres. The focal
length is 1.816 mm at f/1.85, with a half field of 60.615 degrees toward the corner of the image.
The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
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
- Entrance pupil diameter 0.982.
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.17), (52.695, 0), (54.858, 46.8158).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | 28.006 | 0.387 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | 1.696 | 1.566 | air | R2 in the patent |
| 3 | sphere | infinity | -0.143 | air | S1 in the patent, stop |
| 4 | even asphere | 2.005 | 0.433 | 1.551 / 45 | R3 in the patent, element 2 |
| 5 | even asphere | -19.774 | 0.174 | air | R4 in the patent |
| 6 | even asphere | -17.484 | 0.587 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -2.041 | 0.084 | air | R6 in the patent |
| 8 | even asphere | 24.716 | 0.25 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 2.461 | 0.177 | air | R8 in the patent |
| 10 | even asphere | 5.321 | 0.532 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | 126.958 | 0.364 | air | R10 in the patent |
| 12 | even asphere | -9.684 | 0.673 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -0.975 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 1.117 | 0.35 | 1.68 / 18.4 | R13 in the patent, element 7 |
| 15 | even asphere | 0.601 | 0.7 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.325 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.17 | 1.5587E-03 | 5.0898E-02 | -2.2938E-01 | 9.6512E-01 | -2.6675E+00 | 5.0077E+00 | -6.0519E+00 |
| 5 | 10 | -3.3986E-02 | 9.9154E-02 | -6.9860E-01 | 3.5577E+00 | -1.0731E+01 | 1.9945E+01 | -2.2664E+01 |
| 6 | 10 | -1.1517E-01 | -9.6335E-02 | 5.3314E-03 | 6.8598E-01 | -4.4753E+00 | 1.2424E+01 | -1.9075E+01 |
| 7 | 0.99819 | -7.1119E-02 | 4.8090E-02 | -2.1759E+00 | 1.0180E+01 | -2.4175E+01 | 3.3731E+01 | -2.8025E+01 |
| 8 | -10 | -1.6323E-01 | 1.4331E-01 | -2.0665E+00 | 6.8335E+00 | -1.1312E+01 | 1.0211E+01 | -4.6417E+00 |
| 9 | 1.2186 | -2.3618E-01 | 4.7723E-01 | -1.7190E+00 | 3.7601E+00 | -5.0625E+00 | 4.3216E+00 | -2.2637E+00 |
| 10 | -5.1285 | -2.0778E-01 | 6.9597E-02 | 3.9984E-01 | -1.3145E+00 | 1.8865E+00 | -1.4151E+00 | 5.7586E-01 |
| 11 | -10 | -3.9284E-02 | -4.1433E-01 | 8.6382E-01 | -1.1186E+00 | 9.5516E-01 | -5.2970E-01 | 1.8730E-01 |
| 12 | 10 | 2.8379E-01 | -5.6443E-01 | 6.5610E-01 | -5.6671E-01 | 3.9423E-01 | -1.9815E-01 | 6.3684E-02 |
| 13 | -5.7821 | -1.1318E-02 | 1.5851E-02 | -6.4114E-02 | 6.0577E-02 | 5.7260E-03 | -2.4908E-02 | 1.0889E-02 |
| 14 | -2.4323 | -2.9891E-01 | 2.3994E-01 | -2.9510E-01 | 3.0219E-01 | -1.9473E-01 | 7.7008E-02 | -1.8348E-02 |
| 15 | -3.5923 | -8.3718E-02 | -2.7882E-02 | 5.7065E-02 | -3.5326E-02 | 1.2495E-02 | -2.7759E-03 | 3.8428E-04 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 4.2163E+00 | -1.2727E+00 |
| 5 | 1.4571E+01 | -4.0577E+00 |
| 6 | 1.5135E+01 | -4.6984E+00 |
| 7 | 1.2815E+01 | -2.4661E+00 |
| 8 | 6.8762E-01 | 8.1202E-02 |
| 9 | 6.5841E-01 | -8.1159E-02 |
| 10 | -1.2015E-01 | 9.9311E-03 |
| 11 | -3.9483E-02 | 3.9037E-03 |
| 12 | -1.1554E-02 | 8.9561E-04 |
| 13 | -1.9497E-03 | 1.2968E-04 |
| 14 | 2.4247E-03 | -1.3643E-04 |
| 15 | -3.0481E-05 | 1.0635E-06 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -3.2353 | 0.70197 |
| x^4 y^0 | 1.3026E-01 | 1.5694E-01 |
| x^2 y^2 | 2.6134E-01 | 3.1640E-01 |
| x^0 y^4 | 1.3017E-01 | 1.5671E-01 |
| x^6 y^0 | -9.0669E-02 | 2.6095E-02 |
| x^4 y^2 | -2.7382E-01 | 6.9905E-02 |
| x^2 y^4 | -2.7305E-01 | 7.4047E-02 |
| x^0 y^6 | -9.0648E-02 | 2.4494E-02 |
| x^8 y^0 | 4.7427E-02 | -2.9350E-01 |
| x^6 y^2 | 1.9088E-01 | -1.1675E+00 |
| x^4 y^4 | 2.8583E-01 | -1.7655E+00 |
| x^2 y^6 | 1.9062E-01 | -1.1682E+00 |
| x^0 y^8 | 4.7530E-02 | -2.8535E-01 |
| x^10 y^0 | -1.7348E-02 | 5.2890E-01 |
| x^8 y^2 | -8.6918E-02 | 2.6364E+00 |
| x^6 y^4 | -1.7353E-01 | 5.3511E+00 |
| x^4 y^6 | -1.7373E-01 | 5.2911E+00 |
| x^2 y^8 | -8.7145E-02 | 2.6411E+00 |
| x^0 y^10 | -1.7444E-02 | 5.1854E-01 |
| x^12 y^0 | 3.9817E-03 | -4.8303E-01 |
| x^10 y^2 | 2.3827E-02 | -2.8664E+00 |
| x^8 y^4 | 5.9309E-02 | -7.3535E+00 |
| x^6 y^6 | 7.9125E-02 | -9.7242E+00 |
| x^4 y^8 | 5.9790E-02 | -7.1766E+00 |
| x^2 y^10 | 2.3817E-02 | -2.9227E+00 |
| x^0 y^12 | 4.0022E-03 | -4.8480E-01 |
| x^14 y^0 | -5.1926E-04 | 2.3297E-01 |
| x^12 y^2 | -3.6132E-03 | 1.5953E+00 |
| x^10 y^4 | -1.0782E-02 | 4.9324E+00 |
| x^8 y^6 | -1.7761E-02 | 8.3015E+00 |
| x^6 y^8 | -1.8161E-02 | 8.0514E+00 |
| x^4 y^10 | -1.0870E-02 | 4.8172E+00 |
| x^2 y^12 | -3.5190E-03 | 1.6765E+00 |
| x^0 y^14 | -5.1274E-04 | 2.4346E-01 |
| x^16 y^0 | 2.9258E-05 | -4.9861E-02 |
| x^14 y^2 | 2.3245E-04 | -3.8738E-01 |
| x^12 y^4 | 8.1426E-04 | -1.3874E+00 |
| x^10 y^6 | 1.5768E-03 | -2.8484E+00 |
| x^8 y^8 | 1.9961E-03 | -3.5061E+00 |
| x^6 y^10 | 1.6819E-03 | -2.6961E+00 |
| x^4 y^12 | 7.9298E-04 | -1.3847E+00 |
| x^2 y^14 | 2.1004E-04 | -4.2000E-01 |
| x^0 y^16 | 2.7012E-05 | -5.4656E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.816 | mm | 0.00726 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.323 | mm | 0.0266 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 3.314 | mm | 0.0265 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.174 | mm | 0.0334 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.998 | mm | 0.032 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 10.153 | mm | 0.0812 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.931 | mm | 0.0154 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.616 | mm | 0.0209 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.17) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (52.695, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.858, 46.8158) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.709 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.709.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.143 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element4` (calculated -4.038), `f_element7` (calculated -2.637): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
