# Wide-angle lens with freeform surfaces, 7 elements, 1.728 mm, f/1.85

- lens: US12001080B2/embodiment-1
- source: US12001080B2
- example: Embodiment 1, tables 1, 2, 3
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.728
- f_number: 1.85
- half_field_deg: 60.55
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
7 elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.728 mm at f/1.85, with a half field of 60.55 degrees toward the corner of the image. The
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
- Stop: surface 3.
- Entrance pupil diameter 0.934.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.62), (53.735, 0), (54.7864, 46.74).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -15.953 | 0.398 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 1.778 | 1.569 | air | R2 in the patent |
| 3 | sphere | infinity | -0.097 | air | S1 in the patent, stop |
| 4 | even asphere | 1.975 | 0.704 | 1.5444 / 56.43 | R3 in the patent, element 2 |
| 5 | even asphere | -1.956 | 0.04 | air | R4 in the patent |
| 6 | even asphere | -8.186 | 0.28 | 1.566 / 37.7 | R5 in the patent, element 3 |
| 7 | even asphere | 163.478 | 0.401 | air | R6 in the patent |
| 8 | even asphere | 28.844 | 0.25 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 2.327 | 0.068 | air | R8 in the patent |
| 10 | even asphere | 4.355 | 0.571 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -4.514 | 0.192 | air | R10 in the patent |
| 12 | even asphere | -4.288 | 0.764 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -0.995 | 0.04 | air | R12 in the patent |
| 14 | XY polynomial | 1.299 | 0.4 | 1.68 / 18.4 | R13 in the patent, element 7 |
| 15 | XY polynomial | 0.684 | 0.7 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.221 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.6827 | 1.9241E-01 | -1.6736E-01 | 1.2062E-01 | -6.8499E-02 | 2.8435E-02 | -8.2431E-03 | 1.5670E-03 |
| 2 | 0.96582 | 2.3323E-01 | 6.0234E-03 | -4.9226E-01 | 1.3359E+00 | -2.0154E+00 | 1.8744E+00 | -1.0517E+00 |
| 4 | 0.41851 | 5.1973E-03 | 1.3082E-01 | -1.0579E+00 | 5.1150E+00 | -1.5359E+01 | 2.8906E+01 | -3.3510E+01 |
| 5 | -10 | 3.5705E-01 | -1.8344E+00 | 6.9315E+00 | -1.9693E+01 | 3.9885E+01 | -5.5190E+01 | 4.8873E+01 |
| 6 | -10 | 3.8718E-01 | -2.0985E+00 | 7.4250E+00 | -1.9997E+01 | 3.6863E+01 | -4.4352E+01 | 3.2187E+01 |
| 7 | 10 | -2.2194E-01 | 3.0955E-02 | -2.7857E-01 | 1.2808E+00 | -3.5163E+00 | 5.9891E+00 | -6.0975E+00 |
| 8 | 7.0291 | -4.2835E-01 | 2.8386E-01 | -4.4365E-01 | -1.3774E+00 | 8.2380E+00 | -1.6015E+01 | 1.6064E+01 |
| 9 | 0.96713 | -6.2175E-01 | 1.8432E+00 | -4.4250E+00 | 7.1876E+00 | -7.7277E+00 | 5.4439E+00 | -2.4177E+00 |
| 10 | 3.7442 | -4.9725E-01 | 1.9447E+00 | -4.1484E+00 | 5.5608E+00 | -4.8961E+00 | 2.8211E+00 | -1.0342E+00 |
| 11 | -1.9262 | -6.2503E-02 | 2.4508E-01 | -4.5772E-01 | 4.9007E-01 | -3.6177E-01 | 2.3290E-01 | -1.3136E-01 |
| 12 | 2.2377 | 2.4641E-01 | -3.1313E-01 | 3.7854E-01 | -3.8577E-01 | 2.5217E-01 | -8.6207E-02 | 9.2506E-03 |
| 13 | -6.0747 | -1.7348E-01 | 3.8962E-01 | -6.6058E-01 | 8.4539E-01 | -7.3059E-01 | 3.9931E-01 | -1.2955E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.7474E-04 | 8.6512E-06 |
| 2 | 3.1844E-01 | -4.0439E-02 |
| 4 | 2.1935E+01 | -6.2665E+00 |
| 5 | -2.4899E+01 | 5.5271E+00 |
| 6 | -1.2339E+01 | 1.8697E+00 |
| 7 | 3.3268E+00 | -6.9527E-01 |
| 8 | -8.5249E+00 | 1.9004E+00 |
| 9 | 6.1274E-01 | -6.7588E-02 |
| 10 | 2.2420E-01 | -2.2668E-02 |
| 11 | 4.6520E-02 | -6.7927E-03 |
| 12 | 2.2213E-03 | -5.1906E-04 |
| 13 | 2.2601E-02 | -1.6298E-03 |

| term | surface 14 | surface 15 |
|---|---|---|
| K | -2.6226 | -4.0156 |
| x^4 y^0 | -2.9368E-01 | -1.1852E-01 |
| x^2 y^2 | -5.9001E-01 | -2.4229E-01 |
| x^0 y^4 | -2.9212E-01 | -1.1609E-01 |
| x^6 y^0 | 2.1315E-01 | 4.9846E-02 |
| x^4 y^2 | 6.3813E-01 | 1.5369E-01 |
| x^2 y^4 | 6.4294E-01 | 1.5626E-01 |
| x^0 y^6 | 2.1129E-01 | 4.7042E-02 |
| x^8 y^0 | -1.6735E-01 | -2.1009E-02 |
| x^6 y^2 | -6.6467E-01 | -8.4548E-02 |
| x^4 y^4 | -9.9791E-01 | -1.2782E-01 |
| x^2 y^6 | -6.6941E-01 | -8.5712E-02 |
| x^0 y^8 | -1.6726E-01 | -2.0339E-02 |
| x^10 y^0 | 1.1364E-01 | 7.0961E-03 |
| x^8 y^2 | 5.6659E-01 | 3.5471E-02 |
| x^6 y^4 | 1.1335E+00 | 7.0672E-02 |
| x^4 y^6 | 1.1330E+00 | 7.0497E-02 |
| x^2 y^8 | 5.6705E-01 | 3.5611E-02 |
| x^0 y^10 | 1.1426E-01 | 7.2340E-03 |
| x^12 y^0 | -6.0950E-02 | -1.6065E-03 |
| x^10 y^2 | -3.6609E-01 | -9.6785E-03 |
| x^8 y^4 | -9.1605E-01 | -2.4214E-02 |
| x^6 y^6 | -1.2215E+00 | -3.2009E-02 |
| x^4 y^8 | -9.1501E-01 | -2.4162E-02 |
| x^2 y^10 | -3.6496E-01 | -9.6639E-03 |
| x^0 y^12 | -6.0958E-02 | -1.5944E-03 |
| x^14 y^0 | 2.4157E-02 | 2.1872E-04 |
| x^12 y^2 | 1.6929E-01 | 1.5288E-03 |
| x^10 y^4 | 5.0745E-01 | 4.6375E-03 |
| x^8 y^6 | 8.4601E-01 | 7.6715E-03 |
| x^6 y^8 | 8.4648E-01 | 7.7482E-03 |
| x^4 y^10 | 5.0773E-01 | 4.5992E-03 |
| x^2 y^12 | 1.6921E-01 | 1.5278E-03 |
| x^0 y^14 | 2.4016E-02 | 2.0886E-04 |
| x^16 y^0 | -6.4382E-03 | -1.4671E-05 |
| x^14 y^2 | -5.1484E-02 | -1.1643E-04 |
| x^12 y^4 | -1.7985E-01 | -3.9242E-04 |
| x^10 y^6 | -3.5969E-01 | -8.0738E-04 |
| x^8 y^8 | -4.5007E-01 | -1.0237E-03 |
| x^6 y^10 | -3.5933E-01 | -7.8180E-04 |
| x^4 y^12 | -1.8090E-01 | -4.0770E-04 |
| x^2 y^14 | -5.1749E-02 | -1.3499E-04 |
| x^0 y^16 | -6.4141E-03 | -2.0402E-05 |
| x^18 y^0 | 1.0024E-03 | -3.1564E-09 |
| x^16 y^2 | 8.9868E-03 | 7.9800E-08 |
| x^14 y^4 | 3.6084E-02 | -9.7556E-08 |
| x^12 y^6 | 8.4236E-02 | -5.1762E-07 |
| x^10 y^8 | 1.2631E-01 | -8.6804E-06 |
| x^8 y^10 | 1.2613E-01 | 1.2396E-06 |
| x^6 y^12 | 8.4039E-02 | 3.5586E-06 |
| x^4 y^14 | 3.6243E-02 | 3.2603E-06 |
| x^2 y^16 | 8.9925E-03 | -4.1682E-06 |
| x^0 y^18 | 1.0027E-03 | -2.6177E-07 |
| x^20 y^0 | -6.7601E-05 | 4.3027E-08 |
| x^18 y^2 | -6.6796E-04 | 4.6067E-07 |
| x^16 y^4 | -3.0597E-03 | 1.3295E-06 |
| x^14 y^6 | -8.2227E-03 | 3.4643E-06 |
| x^12 y^8 | -1.4308E-02 | 9.5335E-06 |
| x^10 y^10 | -1.7085E-02 | 1.1551E-05 |
| x^8 y^12 | -1.4403E-02 | 3.8527E-06 |
| x^6 y^14 | -8.0943E-03 | 4.2644E-07 |
| x^4 y^16 | -2.9829E-03 | 3.6317E-06 |
| x^2 y^18 | -6.4340E-04 | 3.8640E-06 |
| x^0 y^20 | -6.7601E-05 | 3.0121E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.728 | mm | 0.00691 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -2.907 | mm | 0.0233 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 1.921 | mm | 0.0154 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -13.699 | mm | 0.11 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.7 | mm | 0.051 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 4.153 | mm | 0.0332 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 2.193 | mm | 0.0175 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.866 | mm | 0.0229 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.62) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.735, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.7864, 46.74) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.711 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.711.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.097 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `ih_d`: printed 3, calculated 3.143. No misprint was found that explains it.
- A second AI compared the numbers with the source and found no mistake.
