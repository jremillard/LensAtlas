# Wide-angle lens with freeform surfaces, 7 elements, 2.142 mm, f/2

- lens: US11835685B2/embodiment-4
- source: US11835685B2
- example: Embodiment 4, tables 10, 11, 12
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.142
- f_number: 2
- half_field_deg: 56.7
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd., from the patent "Camera optical lens". It has 7
elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 2.142 mm at f/2, with a half field of 56.7 degrees toward the corner of the image. The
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
- Entrance pupil diameter 1.071.
- Fields, field angle in deg as (x, y): (0, 0), (0, 39.73), (48.505, 0), (50.6107, 42.409).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.618 | 0.253 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 6.924 | 0.109 | air | R2 in the patent |
| 3 | even asphere | 1.874 | 0.231 | 1.64 / 23.54 | R3 in the patent, element 2 |
| 4 | even asphere | 2.468 | 0.457 | air | R4 in the patent |
| 5 | sphere | infinity | 0.01 | air | S1 in the patent, stop |
| 6 | even asphere | 1.907 | 0.487 | 1.55 / 56.1 | R5 in the patent, element 3 |
| 7 | even asphere | -2.328 | 0.217 | air | R6 in the patent |
| 8 | even asphere | -11.747 | 0.22 | 1.67 / 20.4 | R7 in the patent, element 4 |
| 9 | even asphere | 3.153 | 0.062 | air | R8 in the patent |
| 10 | even asphere | -18.564 | 0.321 | 1.55 / 56.1 | R9 in the patent, element 5 |
| 11 | even asphere | -4.183 | 0.109 | air | R10 in the patent |
| 12 | XY polynomial | -7.229 | 0.598 | 1.55 / 56.1 | R11 in the patent, element 6 |
| 13 | XY polynomial | -1.413 | 0.287 | air | R12 in the patent |
| 14 | even asphere | 1.278 | 0.519 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | 0.745 | 0.501 | air | R14 in the patent |
| 16 | sphere | infinity | 0.221 | 1.52 / 64.2 | R15 in the patent |
| 17 | sphere | infinity | 0.328 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -44.5 | 2.9538E-01 | -3.7899E-01 | 3.3780E-01 | -2.1377E-01 | 8.6783E-02 | -2.0222E-02 | 2.1339E-03 |
| 2 | 18.444 | 6.5089E-01 | -7.5319E-01 | 2.4660E-01 | 1.3253E+00 | -2.9750E+00 | 2.3063E+00 | -5.9338E-01 |
| 3 | 1.5158 | -1.0174E-02 | 9.2189E-02 | -1.9018E-03 | -6.2765E-02 | -6.1270E-02 | -3.2619E-02 | -1.9838E-03 |
| 4 | 5.1232 | -5.6270E-02 | 3.9361E-01 | -1.7369E-01 | -2.8929E-01 | -8.9646E-02 | 1.0420E+00 | 1.6281E+00 |
| 6 | 2.6083 | 2.5244E-02 | -2.4537E-01 | 2.0901E-01 | 7.7745E-01 | 6.2893E-01 | -8.0967E+00 | -3.7238E+00 |
| 7 | 6.4052 | -1.1504E-01 | 2.0281E-01 | 3.8552E-02 | -2.1815E-01 | -1.7254E-01 | 1.8032E+00 | 1.6531E+00 |
| 8 | 189.93 | -9.1234E-01 | 2.7164E+00 | -1.4070E+01 | 6.9393E+01 | -2.4866E+02 | 5.8271E+02 | -8.0731E+02 |
| 9 | -48.986 | -6.6145E-01 | 2.4850E+00 | -8.7205E+00 | 2.1216E+01 | -3.3185E+01 | 3.6152E+01 | -2.7454E+01 |
| 10 | 399.47 | -3.1204E-01 | 2.0906E+00 | -8.2149E+00 | 2.1070E+01 | -3.4286E+01 | 3.6453E+01 | -2.4951E+01 |
| 11 | 5.7252 | -2.3524E-02 | 5.2521E-02 | -2.7515E-03 | 2.9125E-03 | 5.9575E-03 | -1.3850E-03 | -1.2250E-02 |
| 14 | -10.826 | -3.4171E-01 | 2.8424E-01 | -1.1842E-01 | -1.9341E-01 | 3.8454E-01 | -3.2599E-01 | 1.5168E-01 |
| 15 | -3.9076 | -1.8334E-01 | 1.6566E-01 | -1.1493E-01 | 5.5886E-02 | -1.8692E-02 | 4.1764E-03 | -5.9211E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.4791E-05 | -3.6228E-06 |
| 2 | -2.1919E-02 | 1.7634E-02 |
| 3 | 5.1048E-03 | -3.6735E-02 |
| 4 | 7.5858E-01 | -5.7452E+00 |
| 6 | 4.4837E+01 | -4.1212E+01 |
| 7 | -9.6105E+00 | 8.7258E+00 |
| 8 | 5.7967E+02 | -1.5833E+02 |
| 9 | 1.1987E+01 | -1.9142E+00 |
| 10 | 9.8667E+00 | -1.7674E+00 |
| 11 | -1.1912E-02 | -2.0324E-03 |
| 14 | -3.6718E-02 | 3.5785E-03 |
| 15 | 4.8015E-05 | -1.6935E-06 |

| term | surface 12 | surface 13 |
|---|---|---|
| K | -110.71 | -0.35639 |
| x^4 y^0 | 4.1517E-02 | -2.2373E-01 |
| x^2 y^2 | 8.2801E-02 | -4.5102E-01 |
| x^0 y^4 | 4.1454E-02 | -2.2370E-01 |
| x^6 y^0 | 5.3539E-04 | 1.1989E+00 |
| x^4 y^2 | 2.5065E-04 | 3.5970E+00 |
| x^2 y^4 | 2.1994E-03 | 3.5982E+00 |
| x^0 y^6 | 8.5012E-04 | 1.1991E+00 |
| x^8 y^0 | 7.0032E-04 | -2.7762E+00 |
| x^6 y^2 | 2.4060E-03 | -1.1104E+01 |
| x^4 y^4 | 5.2310E-03 | -1.6653E+01 |
| x^2 y^6 | 3.2114E-03 | -1.1104E+01 |
| x^0 y^8 | 1.0359E-03 | -2.7760E+00 |
| x^10 y^0 | 1.6750E-03 | 4.7067E+00 |
| x^8 y^2 | 8.2282E-03 | 2.3533E+01 |
| x^6 y^4 | 1.7961E-02 | 4.7070E+01 |
| x^4 y^6 | 2.1062E-02 | 4.7067E+01 |
| x^2 y^8 | 7.3906E-03 | 2.3533E+01 |
| x^0 y^10 | 1.8553E-03 | 4.7067E+00 |
| x^12 y^0 | -9.7935E-04 | -5.4166E+00 |
| x^10 y^2 | -5.9372E-03 | -3.2500E+01 |
| x^8 y^4 | -1.1465E-02 | -8.1248E+01 |
| x^6 y^6 | -1.1307E-02 | -1.0833E+02 |
| x^4 y^8 | -1.4437E-02 | -8.1250E+01 |
| x^2 y^10 | -7.5596E-03 | -3.2500E+01 |
| x^0 y^12 | -9.7732E-04 | -5.4174E+00 |
| x^14 y^0 | -7.1392E-03 | 4.1000E+00 |
| x^12 y^2 | -5.0344E-02 | 2.8700E+01 |
| x^10 y^4 | -1.4469E-01 | 8.6100E+01 |
| x^8 y^6 | -2.3695E-01 | 1.4350E+02 |
| x^6 y^8 | -2.4520E-01 | 1.4350E+02 |
| x^4 y^10 | -1.5396E-01 | 8.6099E+01 |
| x^2 y^12 | -5.1580E-02 | 2.8700E+01 |
| x^0 y^14 | -7.2669E-03 | 4.1002E+00 |
| x^16 y^0 | -9.9938E-04 | -1.9338E+00 |
| x^14 y^2 | -8.0064E-03 | -1.5470E+01 |
| x^12 y^4 | -2.1581E-02 | -5.4145E+01 |
| x^10 y^6 | -3.7909E-02 | -1.0829E+02 |
| x^8 y^8 | -5.8565E-02 | -1.3537E+02 |
| x^6 y^10 | -6.0717E-02 | -1.0829E+02 |
| x^4 y^12 | -3.1799E-02 | -5.4146E+01 |
| x^2 y^14 | -8.7281E-03 | -1.5470E+01 |
| x^0 y^16 | -1.1965E-03 | -1.9336E+00 |
| x^18 y^0 | 5.8112E-03 | 5.0889E-01 |
| x^16 y^2 | 5.2418E-02 | 4.5802E+00 |
| x^14 y^4 | 2.1421E-01 | 1.8320E+01 |
| x^12 y^6 | 5.0444E-01 | 4.2748E+01 |
| x^10 y^8 | 7.4174E-01 | 6.4122E+01 |
| x^8 y^10 | 7.2808E-01 | 6.4120E+01 |
| x^6 y^12 | 4.8182E-01 | 4.2746E+01 |
| x^4 y^14 | 2.0863E-01 | 1.8320E+01 |
| x^2 y^16 | 5.2514E-02 | 4.5797E+00 |
| x^0 y^18 | 5.5448E-03 | 5.0894E-01 |
| x^20 y^0 | -4.7238E-03 | -5.6605E-02 |
| x^18 y^2 | -4.6976E-02 | -5.6593E-01 |
| x^16 y^4 | -2.0924E-01 | -2.5469E+00 |
| x^14 y^6 | -5.6070E-01 | -6.7914E+00 |
| x^12 y^8 | -1.0162E+00 | -1.1882E+01 |
| x^10 y^10 | -1.2070E+00 | -1.4263E+01 |
| x^8 y^12 | -9.9693E-01 | -1.1888E+01 |
| x^6 y^14 | -5.6595E-01 | -6.7934E+00 |
| x^4 y^16 | -2.0705E-01 | -2.5482E+00 |
| x^2 y^18 | -4.5972E-02 | -5.6656E-01 |
| x^0 y^20 | -5.0564E-03 | -5.6536E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.142 | mm | 0.00857 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.44 | mm | 0.0275 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 10.448 | mm | 0.0836 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 1.98 | mm | 0.0158 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.65 | mm | 0.0292 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 9.7 | mm | 0.0776 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 3.067 | mm | 0.0245 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -4.996 | mm | 0.04 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 39.73) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (48.505, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (50.6107, 42.409) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.93 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.93.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The table prints d11 for d10.
- **Doubtful values** `f_element2` (calculated 10.56), `f_element4` (calculated -3.688): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
