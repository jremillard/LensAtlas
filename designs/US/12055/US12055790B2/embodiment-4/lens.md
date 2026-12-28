# Wide-angle lens with freeform surfaces, 8 elements, 2.107 mm, f/2

- lens: US12055790B2/embodiment-4
- source: US12055790B2
- example: Embodiment 4, tables 10, 11, 12
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.107
- f_number: 2
- half_field_deg: 61.175
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD., from the patent "Camera optical lens". It has
8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal
length is 2.107 mm at f/2, with a half field of 61.175 degrees toward the corner of the image. The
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
- Entrance pupil diameter 1.054.
- Fields, field angle in deg as (x, y): (0, 0), (0, 39.08), (49.355, 0), (55.4758, 47.4728).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -12.917 | 0.361 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 2.176 | 0.411 | air | R2 in the patent |
| 3 | sphere | infinity | -0.103 | air | S1 in the patent, stop |
| 4 | XY polynomial | 2.308 | 0.173 | 1.5444 / 55.82 | R3 in the patent, element 2 |
| 5 | XY polynomial | 1.968 | 0.05 | air | R4 in the patent |
| 6 | even asphere | 2.03 | 0.25 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -2.893 | 0.049 | air | R6 in the patent |
| 8 | even asphere | -3.602 | 0.335 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | -2.254 | 0.05 | air | R8 in the patent |
| 10 | even asphere | 3.372 | 0.22 | 1.6613 / 20.37 | R9 in the patent, element 5 |
| 11 | even asphere | 2.044 | 0.169 | air | R10 in the patent |
| 12 | even asphere | 7.101 | 0.547 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | even asphere | -3.175 | 0.188 | air | R12 in the patent |
| 14 | even asphere | -1.528 | 0.691 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | -0.878 | 0.035 | air | R14 in the patent |
| 16 | even asphere | 1.723 | 0.538 | 1.6449 / 22.54 | R15 in the patent, element 8 |
| 17 | even asphere | 0.78 | 0.509 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.421 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -375.12 | 2.9030E-01 | -3.8089E-01 | 3.0985E-01 | -2.0615E-01 | 8.4214E-02 | -1.9393E-02 | 9.0753E-03 |
| 2 | -1.9063 | 6.5590E-01 | -3.3023E-01 | -2.3397E+00 | 1.9735E+01 | -7.0588E+01 | 1.2545E+02 | -9.6265E+01 |
| 6 | -1.1363 | -1.5158E-02 | -2.0336E-02 | -1.6798E-02 | -3.6884E-03 | -9.2063E-03 | -9.6198E-03 | -2.7075E-02 |
| 7 | -34.691 | 6.1534E-02 | 2.8467E-01 | -3.1322E-01 | -3.8686E-01 | 6.0728E-01 | 1.9446E+00 | -3.2321E+00 |
| 8 | -39.142 | 1.8609E-01 | -5.9143E-02 | -3.7957E-01 | 1.3956E-01 | 4.5627E-01 | -1.9911E-01 | -1.2749E+00 |
| 9 | 0.10443 | -1.3700E-01 | 6.1357E-01 | -2.9873E+00 | 5.8991E+00 | -6.2843E+00 | 2.1077E+00 | 5.2931E-01 |
| 10 | -13.9 | -5.2771E-01 | 1.3686E+00 | -4.6621E+00 | 8.6592E+00 | -1.1329E+01 | 8.1176E+00 | -1.9444E+00 |
| 11 | -0.52436 | -4.9837E-01 | 1.0400E+00 | -2.3956E+00 | 3.2538E+00 | -2.7327E+00 | 1.2910E+00 | -2.2858E-01 |
| 12 | -81.39 | -1.8912E-01 | 4.0883E-01 | -7.8334E-01 | 1.0961E+00 | -1.0184E+00 | 5.4979E-01 | -1.1526E-01 |
| 13 | 3.3723 | 5.0523E-02 | -6.7507E-01 | 2.7803E+00 | -6.9818E+00 | 1.0083E+01 | -8.7468E+00 | 4.6054E+00 |
| 14 | -0.012851 | 3.9568E-01 | -6.8610E-01 | 1.7239E+00 | -3.1587E+00 | 3.1662E+00 | -1.7162E+00 | 4.6716E-01 |
| 15 | -2.3981 | 2.5553E-02 | 6.3667E-02 | -3.0532E-01 | 7.8299E-01 | -1.0025E+00 | 6.5359E-01 | -2.0955E-01 |
| 16 | -11.977 | -7.1471E-02 | -3.7478E-01 | 8.2843E-01 | -1.2666E+00 | 1.3321E+00 | -9.3247E-01 | 4.0036E-01 |
| 17 | -4.1917 | -1.5016E-01 | 9.5241E-02 | -5.0791E-02 | 2.0728E-02 | -6.4990E-03 | 1.4728E-03 | -2.2038E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.5889E-03 | 6.4254E-04 |
| 2 | -5.4391E+00 | 3.4895E+01 |
| 6 | -9.1553E-01 | -5.8448E+00 |
| 7 | 2.8933E+00 | -9.0944E+00 |
| 8 | 3.4705E+00 | -4.3426E+00 |
| 9 | -4.7160E-01 | 2.8289E+00 |
| 10 | 4.7167E-01 | 4.1541E-01 |
| 11 | 1.0608E-02 | 8.7990E-04 |
| 12 | 1.4419E-03 | -3.3421E-03 |
| 13 | -1.3687E+00 | 1.7917E-01 |
| 14 | -4.6016E-02 | -5.7516E-04 |
| 15 | 2.5955E-02 | 1.9808E-04 |
| 16 | -9.3117E-02 | 8.9123E-03 |
| 17 | 1.9146E-05 | -7.1779E-07 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | 4.7185 | -2.2997 |
| x^4 y^0 | 2.1980E-01 | -3.7764E-02 |
| x^2 y^2 | 4.3797E-01 | -7.6944E-02 |
| x^0 y^4 | 2.1986E-01 | -3.7545E-02 |
| x^6 y^0 | -9.3451E-01 | -1.6098E-02 |
| x^4 y^2 | -2.8093E+00 | -8.2244E-02 |
| x^2 y^4 | -2.8077E+00 | -6.0061E-02 |
| x^0 y^6 | -9.3301E-01 | -1.5232E-02 |
| x^8 y^0 | 4.6038E+00 | 3.4932E-02 |
| x^6 y^2 | 1.8382E+01 | 1.3155E-01 |
| x^4 y^4 | 2.7562E+01 | 2.5267E-01 |
| x^2 y^6 | 1.8400E+01 | 1.2246E-01 |
| x^0 y^8 | 4.6042E+00 | 3.5353E-02 |
| x^10 y^0 | -1.5322E+01 | 1.1213E-01 |
| x^8 y^2 | -7.6717E+01 | 6.7347E-01 |
| x^6 y^4 | -1.5319E+02 | 1.3495E+00 |
| x^4 y^6 | -1.5343E+02 | 1.2269E+00 |
| x^2 y^8 | -7.6645E+01 | 5.2057E-01 |
| x^0 y^10 | -1.5323E+01 | 1.1254E-01 |
| x^12 y^0 | 3.3005E+01 | 1.3985E-01 |
| x^10 y^2 | 1.9801E+02 | 8.7027E-01 |
| x^8 y^4 | 4.9562E+02 | 2.9376E+00 |
| x^6 y^6 | 6.6059E+02 | 3.2952E+00 |
| x^4 y^8 | 4.9564E+02 | 2.5233E+00 |
| x^2 y^10 | 1.9804E+02 | 8.8374E-01 |
| x^0 y^12 | 3.2996E+01 | 1.4779E-01 |
| x^14 y^0 | -3.2648E+01 | 1.0415E-02 |
| x^12 y^2 | -2.2845E+02 | 3.4918E-02 |
| x^10 y^4 | -6.8182E+02 | 4.6325E+00 |
| x^8 y^6 | -1.1383E+03 | 1.4286E-01 |
| x^6 y^8 | -1.1392E+03 | 1.3343E-01 |
| x^4 y^10 | -6.8369E+02 | 2.2273E+00 |
| x^2 y^12 | -2.2859E+02 | 6.8689E-02 |
| x^0 y^14 | -3.2665E+01 | -3.1469E-03 |
| x^16 y^0 | -7.7537E-01 | -7.3724E-01 |
| x^14 y^2 | -6.8986E+00 | -6.1069E+00 |
| x^12 y^4 | -2.1005E+01 | -2.1408E+01 |
| x^10 y^6 | -4.3637E+01 | -3.8504E+01 |
| x^8 y^8 | -5.7066E+01 | -4.9062E+01 |
| x^6 y^10 | -4.5209E+01 | -3.9021E+01 |
| x^4 y^12 | -2.2881E+01 | -1.6923E+01 |
| x^2 y^14 | -6.0276E+00 | -5.7798E+00 |
| x^0 y^16 | -8.1079E-01 | -7.4708E-01 |
| x^18 y^0 | -1.0820E+01 | -2.2548E+00 |
| x^16 y^2 | -1.0055E+02 | -2.4020E+01 |
| x^14 y^4 | -3.7250E+02 | -5.2989E+01 |
| x^12 y^6 | -8.7515E+02 | -1.6789E+02 |
| x^10 y^8 | -1.3381E+03 | -2.6513E+02 |
| x^8 y^10 | -1.3376E+03 | -2.7489E+02 |
| x^6 y^12 | -9.2230E+02 | -1.2638E+02 |
| x^4 y^14 | -3.6650E+02 | -7.6659E+01 |
| x^2 y^16 | -9.6789E+01 | -2.0591E+01 |
| x^0 y^18 | -1.0907E+01 | -2.2285E+00 |
| x^20 y^0 | 4.7016E+01 | -2.6362E+00 |
| x^18 y^2 | 4.6572E+02 | -4.3222E+01 |
| x^16 y^4 | 2.2078E+03 | -6.9534E+01 |
| x^14 y^6 | 5.8869E+03 | -3.3188E+02 |
| x^12 y^8 | 1.0137E+04 | -5.9555E+02 |
| x^10 y^10 | 1.2046E+04 | -7.3522E+02 |
| x^8 y^12 | 1.0043E+04 | -7.1446E+02 |
| x^6 y^14 | 5.7274E+03 | -1.9690E+02 |
| x^4 y^16 | 2.1045E+03 | -1.5119E+01 |
| x^2 y^18 | 4.7372E+02 | -3.5131E+01 |
| x^0 y^20 | 4.6810E+01 | -3.3448E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.107 | mm | 0.00843 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.378 | mm | 0.027 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -29.895 | mm | 0.239 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.222 | mm | 0.0178 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 10.131 | mm | 0.081 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.31 | mm | 0.0665 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 4.09 | mm | 0.0327 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 2.743 | mm | 0.0219 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.82 | mm | 0.0226 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 39.08) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (49.355, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (55.4758, 47.4728) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.104 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.104.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.103 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element5` (calculated -8.402), `f_element8` (calculated -2.847): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
