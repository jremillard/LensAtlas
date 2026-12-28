# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US12055790B2/embodiment-1
- source: US12055790B2
- example: Embodiment 1, tables 1, 2, 3
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.8
- half_field_deg: 59.995
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD., from the patent "Camera optical lens". It has
8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal
length is 1.8 mm at f/1.8, with a half field of 59.995 degrees toward the corner of the image. The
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.97), (53.5, 0), (54.177, 46.0963).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.451 | 0.562 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 12.925 | 0.761 | air | R2 in the patent |
| 3 | even asphere | 2.032 | 0.302 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 2.78 | 0.41 | air | R4 in the patent |
| 5 | sphere | infinity | -0.078 | air | S1 in the patent, stop |
| 6 | even asphere | 2.727 | 0.502 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -11.68 | 0.087 | air | R6 in the patent |
| 8 | even asphere | -705.655 | 0.496 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.725 | 0.094 | air | R8 in the patent |
| 10 | even asphere | -11.081 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 5.296 | 0.157 | air | R10 in the patent |
| 12 | even asphere | -3.286 | 0.563 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 12.51 | 0.045 | air | R12 in the patent |
| 14 | even asphere | 3.28 | 0.484 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.02 | 0.04 | air | R14 in the patent |
| 16 | XY polynomial | 1.622 | 0.422 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | XY polynomial | 0.664 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.267 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -21.735 | 8.7919E-02 | -4.6917E-02 | 2.0514E-02 | -6.6389E-03 | 1.5286E-03 | -2.4061E-04 | 2.4519E-05 |
| 2 | -9.7627 | 2.8125E-01 | -2.5352E-01 | 3.1294E-01 | -3.4717E-01 | 3.0653E-01 | -1.9074E-01 | 7.6555E-02 |
| 3 | -0.68027 | 7.5412E-02 | 1.5424E-01 | -9.1125E-01 | 3.6275E+00 | -7.9100E+00 | 9.8680E+00 | -6.5357E+00 |
| 4 | 8.5687 | 1.1697E-01 | -1.6126E-01 | 1.3011E+00 | -3.6367E+00 | 5.6310E+00 | -3.3713E+00 | -3.8162E-01 |
| 6 | -1.7451 | 4.0933E-02 | 5.3046E-02 | -1.2770E-01 | 2.7512E-01 | -2.6487E-01 | 0 | 0 |
| 7 | 8.2783 | -1.3991E-01 | -1.4861E-01 | 4.2741E-01 | -6.8194E-01 | 1.2217E+00 | -8.8214E-01 | 0 |
| 8 | -7.45 | -1.3417E-01 | -3.8861E-02 | -8.1326E-01 | 3.1440E+00 | -5.0951E+00 | 4.4154E+00 | -1.5676E+00 |
| 9 | 0.95296 | -2.6658E-02 | -3.2829E-01 | 8.1228E-01 | -1.9573E+00 | 3.7530E+00 | -4.0478E+00 | 1.8943E+00 |
| 10 | 7.2732 | -2.7722E-01 | -4.0999E-01 | 1.5422E+00 | -5.0185E+00 | 1.0913E+01 | -1.3087E+01 | 7.6560E+00 |
| 11 | -10 | -1.6587E-01 | -1.5286E-01 | 7.5505E-01 | -1.7545E+00 | 2.5664E+00 | -2.0862E+00 | 8.6127E-01 |
| 12 | -7.3541 | -2.1559E-02 | -2.6282E-01 | 1.3271E+00 | -3.1841E+00 | 4.2540E+00 | -3.1280E+00 | 1.1897E+00 |
| 13 | -4.4258 | 2.6897E-02 | -1.7878E+00 | 3.7085E+00 | -3.9391E+00 | 2.2581E+00 | -4.0908E-01 | -2.8785E-01 |
| 14 | 2.2279 | 4.1058E-01 | -1.4407E+00 | 2.6511E+00 | -3.0221E+00 | 2.0678E+00 | -8.2788E-01 | 1.7416E-01 |
| 15 | -0.69072 | 8.3778E-01 | -6.7989E-01 | 8.6379E-01 | -1.2414E+00 | 1.1112E+00 | -5.8802E-01 | 1.8231E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.4552E-06 | 3.8258E-08 |
| 2 | -1.7476E-02 | 1.6955E-03 |
| 3 | 1.7238E+00 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -1.0309E-01 | 0 |
| 10 | -1.6415E+00 | 0 |
| 11 | -1.4160E-01 | 0 |
| 12 | -1.8366E-01 | 0 |
| 13 | 1.8567E-01 | -3.2422E-02 |
| 14 | -1.3021E-02 | -5.0648E-04 |
| 15 | -3.0683E-02 | 2.1676E-03 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -1.4107 | -3.5724 |
| x^4 y^0 | -2.1545E-01 | -2.0298E-01 |
| x^2 y^2 | -4.3232E-01 | -4.0660E-01 |
| x^0 y^4 | -2.1485E-01 | -2.0184E-01 |
| x^6 y^0 | -3.8388E-01 | 1.3092E-01 |
| x^4 y^2 | -1.1519E+00 | 3.9213E-01 |
| x^2 y^4 | -1.1500E+00 | 3.9331E-01 |
| x^0 y^6 | -3.8415E-01 | 1.3056E-01 |
| x^8 y^0 | 9.0693E-01 | -4.9166E-02 |
| x^6 y^2 | 3.6281E+00 | -1.9653E-01 |
| x^4 y^4 | 5.4419E+00 | -2.9479E-01 |
| x^2 y^6 | 3.6277E+00 | -1.9668E-01 |
| x^0 y^8 | 9.0669E-01 | -4.9302E-02 |
| x^10 y^0 | -8.9063E-01 | 5.0563E-03 |
| x^8 y^2 | -4.4531E+00 | 2.5342E-02 |
| x^6 y^4 | -8.9066E+00 | 5.0543E-02 |
| x^4 y^6 | -8.9069E+00 | 5.0627E-02 |
| x^2 y^8 | -4.4537E+00 | 2.5237E-02 |
| x^0 y^10 | -8.9054E-01 | 5.1232E-03 |
| x^12 y^0 | 5.0225E-01 | 3.5508E-03 |
| x^10 y^2 | 3.0136E+00 | 2.1300E-02 |
| x^8 y^4 | 7.5338E+00 | 5.3233E-02 |
| x^6 y^6 | 1.0045E+01 | 7.1001E-02 |
| x^4 y^8 | 7.5338E+00 | 5.3247E-02 |
| x^2 y^10 | 3.0134E+00 | 2.1309E-02 |
| x^0 y^12 | 5.0220E-01 | 3.5473E-03 |
| x^14 y^0 | -1.7475E-01 | -1.6824E-03 |
| x^12 y^2 | -1.2233E+00 | -1.1777E-02 |
| x^10 y^4 | -3.6700E+00 | -3.5335E-02 |
| x^8 y^6 | -6.1164E+00 | -5.8882E-02 |
| x^6 y^8 | -6.1163E+00 | -5.8883E-02 |
| x^4 y^10 | -3.6696E+00 | -3.5332E-02 |
| x^2 y^12 | -1.2231E+00 | -1.1769E-02 |
| x^0 y^14 | -1.7470E-01 | -1.6834E-03 |
| x^16 y^0 | 3.7495E-02 | 3.2755E-04 |
| x^14 y^2 | 2.9997E-01 | 2.6200E-03 |
| x^12 y^4 | 1.0498E+00 | 9.1700E-03 |
| x^10 y^6 | 2.0997E+00 | 1.8341E-02 |
| x^8 y^8 | 2.6246E+00 | 2.2926E-02 |
| x^6 y^10 | 2.0998E+00 | 1.8344E-02 |
| x^4 y^12 | 1.0499E+00 | 9.1710E-03 |
| x^2 y^14 | 3.0000E-01 | 2.6239E-03 |
| x^0 y^16 | 3.7507E-02 | 3.2929E-04 |
| x^18 y^0 | -4.6006E-03 | -3.1395E-05 |
| x^16 y^2 | -4.1405E-02 | -2.8251E-04 |
| x^14 y^4 | -1.6561E-01 | -1.1298E-03 |
| x^12 y^6 | -3.8639E-01 | -2.6361E-03 |
| x^10 y^8 | -5.7966E-01 | -3.9545E-03 |
| x^8 y^10 | -5.7967E-01 | -3.9542E-03 |
| x^6 y^12 | -3.8638E-01 | -2.6363E-03 |
| x^4 y^14 | -1.6561E-01 | -1.1292E-03 |
| x^2 y^16 | -4.1349E-02 | -2.8188E-04 |
| x^0 y^18 | -4.6174E-03 | -3.1981E-05 |
| x^20 y^0 | 2.4909E-04 | 1.2152E-06 |
| x^18 y^2 | 2.4899E-03 | 1.2152E-05 |
| x^16 y^4 | 1.1210E-02 | 5.4685E-05 |
| x^14 y^6 | 2.9899E-02 | 1.4589E-04 |
| x^12 y^8 | 5.2307E-02 | 2.5506E-04 |
| x^10 y^10 | 6.2765E-02 | 3.0598E-04 |
| x^8 y^12 | 5.2286E-02 | 2.5529E-04 |
| x^6 y^14 | 2.9852E-02 | 1.4516E-04 |
| x^4 y^16 | 1.1130E-02 | 5.4330E-05 |
| x^2 y^18 | 2.4566E-03 | 1.1445E-05 |
| x^0 y^20 | 2.5191E-04 | 1.2601E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.724 | mm | 0.0298 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 9.754 | mm | 0.078 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.099 | mm | 0.0328 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.166 | mm | 0.0253 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.188 | mm | 0.0415 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -4.705 | mm | 0.0376 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.484 | mm | 0.0119 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.221 | mm | 0.0178 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.97) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.5, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.177, 46.0963) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.164 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.164.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.078 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 9.844), `f_element5` (calculated -5.239): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
