# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US11886041B2/embodiment-5
- source: US11886041B2
- example: Embodiment 5, tables 13, 14, 15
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.7), (53.505, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.139 | 0.566 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | -58.824 | 0.742 | air | R2 in the patent |
| 3 | even asphere | 3.247 | 0.38 | 1.6501 / 21.44 | R3 in the patent, element 2 |
| 4 | even asphere | 6.046 | 0.465 | air | R4 in the patent |
| 5 | sphere | infinity | -0.062 | air | S1 in the patent, stop |
| 6 | even asphere | 4.042 | 0.252 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | 2.645 | 0.04 | air | R6 in the patent |
| 8 | even asphere | 1.854 | 0.796 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -2.103 | 0.182 | air | R8 in the patent |
| 10 | even asphere | -6.301 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 7.91 | 0.167 | air | R10 in the patent |
| 12 | even asphere | -8.974 | 0.54 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 107.493 | 0.086 | air | R12 in the patent |
| 14 | even asphere | 7.117 | 0.481 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.033 | 0.061 | air | R14 in the patent |
| 16 | even asphere | 1.326 | 0.372 | 1.5661 / 37.7 | R15 in the patent, element 8 |
| 17 | even asphere | 0.601 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.282 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 4.9229 | 1.0411E-01 | -1.1585E-01 | 8.2105E-01 | -2.7358E+00 | 5.9978E+00 | -8.3077E+00 | 6.9714E+00 |
| 4 | 10.448 | 1.8493E-01 | 6.7181E-02 | 6.7975E-02 | 6.7525E-01 | -2.2503E+00 | 3.3259E+00 | -1.7668E+00 |
| 6 | 3.5763 | 9.4402E-02 | 3.6628E-03 | 4.2244E-02 | -7.3208E-02 | 0 | 0 | 0 |
| 7 | 3.7405 | -2.1355E-01 | 4.2829E-01 | -8.5946E-01 | 1.0498E+00 | -5.7072E-01 | 0 | 0 |
| 8 | 0.51028 | -2.2120E-01 | 3.9020E-01 | -8.6665E-01 | 1.3906E+00 | -1.6852E+00 | 1.3282E+00 | -4.6802E-01 |
| 9 | 0.68265 | -1.6285E-01 | 1.1047E-01 | 2.0211E-01 | -8.5557E-01 | 1.2815E+00 | -9.8121E-01 | 3.3915E-01 |
| 10 | 31.013 | -4.7211E-01 | 2.9841E-01 | 3.0999E-01 | -8.9445E-01 | 8.7169E-01 | -3.6778E-01 | 4.6609E-02 |
| 11 | 13.727 | -2.3623E-01 | 6.5064E-02 | 5.4942E-01 | -1.2279E+00 | 1.3516E+00 | -8.3101E-01 | 2.7072E-01 |
| 12 | 42.904 | 8.5434E-02 | -2.4786E-01 | 4.2096E-01 | -3.9763E-01 | 1.5011E-01 | 3.0702E-02 | -3.6732E-02 |
| 13 | 50 | -2.8944E-03 | -3.3350E-01 | 6.5750E-02 | 3.7050E-01 | -3.8478E-01 | 1.5088E-01 | -1.9615E-02 |
| 14 | 9.9959 | 2.2591E-01 | -3.5771E-01 | 2.3645E-01 | 1.1534E-01 | -4.1193E-01 | 3.6323E-01 | -1.5949E-01 |
| 15 | -0.69721 | 5.7150E-01 | -7.6191E-01 | 1.6149E+00 | -2.1033E+00 | 1.5719E+00 | -7.0833E-01 | 1.9167E-01 |
| 16 | -1.159 | -4.6406E-01 | 1.7690E-01 | 7.2990E-02 | -1.2376E-01 | 6.7390E-02 | -2.0052E-02 | 3.4677E-03 |
| 17 | -2.9881 | -2.3704E-01 | 1.8642E-01 | -1.0108E-01 | 3.7560E-02 | -9.5256E-03 | 1.6126E-03 | -1.7403E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -3.2117E+00 | 6.1440E-01 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -3.6846E-02 | 0 |
| 12 | 7.0834E-03 | 0 |
| 13 | -6.1314E-04 | 0 |
| 14 | 3.5814E-02 | -3.2658E-03 |
| 15 | -2.8707E-02 | 1.8298E-03 |
| 16 | -3.2845E-04 | 1.3229E-05 |
| 17 | 1.0820E-05 | -2.9478E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -16.564 | 50 |
| x^4 y^0 | 8.2014E-02 | 2.9280E-01 |
| x^2 y^2 | 1.6432E-01 | 5.8694E-01 |
| x^0 y^4 | 8.2141E-02 | 2.9311E-01 |
| x^6 y^0 | -3.8824E-02 | -2.7350E-01 |
| x^4 y^2 | -1.1661E-01 | -8.2212E-01 |
| x^2 y^4 | -1.1664E-01 | -8.2264E-01 |
| x^0 y^6 | -3.8912E-02 | -2.7371E-01 |
| x^8 y^0 | 1.4884E-02 | 3.6997E-01 |
| x^6 y^2 | 5.9547E-02 | 1.4815E+00 |
| x^4 y^4 | 8.9357E-02 | 2.2192E+00 |
| x^2 y^6 | 5.9554E-02 | 1.4834E+00 |
| x^0 y^8 | 1.4909E-02 | 3.6996E-01 |
| x^10 y^0 | -4.2218E-03 | -4.1059E-01 |
| x^8 y^2 | -2.1106E-02 | -2.0544E+00 |
| x^6 y^4 | -4.2215E-02 | -4.1019E+00 |
| x^4 y^6 | -4.2219E-02 | -4.1062E+00 |
| x^2 y^8 | -2.1098E-02 | -2.0565E+00 |
| x^0 y^10 | -4.2219E-03 | -4.1058E-01 |
| x^12 y^0 | 8.4230E-04 | 3.3208E-01 |
| x^10 y^2 | 5.0534E-03 | 1.9928E+00 |
| x^8 y^4 | 1.2633E-02 | 4.9784E+00 |
| x^6 y^6 | 1.6840E-02 | 6.6446E+00 |
| x^4 y^8 | 1.2639E-02 | 4.9791E+00 |
| x^2 y^10 | 5.0493E-03 | 1.9940E+00 |
| x^0 y^12 | 8.4161E-04 | 3.3214E-01 |
| x^14 y^0 | -1.1366E-04 | -1.7667E-01 |
| x^12 y^2 | -7.9566E-04 | -1.2362E+00 |
| x^10 y^4 | -2.3870E-03 | -3.7097E+00 |
| x^8 y^6 | -3.9791E-03 | -6.1847E+00 |
| x^6 y^8 | -3.9779E-03 | -6.1880E+00 |
| x^4 y^10 | -2.3877E-03 | -3.7042E+00 |
| x^2 y^12 | -7.9666E-04 | -1.2366E+00 |
| x^0 y^14 | -1.1370E-04 | -1.7664E-01 |
| x^16 y^0 | 9.8772E-06 | 5.6727E-02 |
| x^14 y^2 | 7.9009E-05 | 4.5353E-01 |
| x^12 y^4 | 2.7656E-04 | 1.5884E+00 |
| x^10 y^6 | 5.5322E-04 | 3.1745E+00 |
| x^8 y^8 | 6.9149E-04 | 3.9714E+00 |
| x^6 y^10 | 5.5321E-04 | 3.1751E+00 |
| x^4 y^12 | 2.7625E-04 | 1.5884E+00 |
| x^2 y^14 | 7.9286E-05 | 4.5333E-01 |
| x^0 y^16 | 9.8938E-06 | 5.6686E-02 |
| x^18 y^0 | -4.9987E-07 | -9.6777E-03 |
| x^16 y^2 | -4.4965E-06 | -8.7247E-02 |
| x^14 y^4 | -1.7983E-05 | -3.4799E-01 |
| x^12 y^6 | -4.1912E-05 | -8.1339E-01 |
| x^10 y^8 | -6.2907E-05 | -1.2174E+00 |
| x^8 y^10 | -6.2935E-05 | -1.2154E+00 |
| x^6 y^12 | -4.1917E-05 | -8.1678E-01 |
| x^4 y^14 | -1.7952E-05 | -3.5108E-01 |
| x^2 y^16 | -4.3823E-06 | -8.7081E-02 |
| x^0 y^18 | -5.0218E-07 | -9.6767E-03 |
| x^20 y^0 | 1.1205E-08 | 6.4101E-04 |
| x^18 y^2 | 1.1210E-07 | 6.4897E-03 |
| x^16 y^4 | 5.0262E-07 | 2.8766E-02 |
| x^14 y^6 | 1.3384E-06 | 7.7235E-02 |
| x^12 y^8 | 2.3370E-06 | 1.3579E-01 |
| x^10 y^10 | 2.8141E-06 | 1.5918E-01 |
| x^8 y^12 | 2.3381E-06 | 1.3505E-01 |
| x^6 y^14 | 1.3454E-06 | 7.9469E-02 |
| x^4 y^16 | 4.9988E-07 | 2.9678E-02 |
| x^2 y^18 | 9.0125E-08 | 6.4998E-03 |
| x^0 y^20 | 1.1724E-08 | 6.4196E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -4.079 | mm | 0.0326 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 10.149 | mm | 0.0812 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -14.965 | mm | 0.12 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 1.942 | mm | 0.0155 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.073 | mm | 0.0406 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -15.14 | mm | 0.121 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.687 | mm | 0.0135 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.376 | mm | 0.019 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.7) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.505, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.4 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.4.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.062 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 10.24), `f_element5` (calculated -5.123): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
