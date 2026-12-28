# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US12411315B2/embodiment-1
- source: US12411315B2
- example: Embodiment 1, tables 1, 2, 3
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

A wide-angle lens by Changzhou Raytech Optronics Co., Ltd., from the patent "Camera optical lens".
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.47), (53.685, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.685 | 0.589 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 6.479 | 0.784 | air | R2 in the patent |
| 3 | even asphere | 1.853 | 0.317 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 3.017 | 0.39 | air | R4 in the patent |
| 5 | sphere | infinity | -0.083 | air | S1 in the patent, stop |
| 6 | even asphere | 2.71 | 0.47 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -22.486 | 0.095 | air | R6 in the patent |
| 8 | even asphere | -861.494 | 0.486 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.875 | 0.068 | air | R8 in the patent |
| 10 | even asphere | -11.503 | 0.276 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 5.995 | 0.151 | air | R10 in the patent |
| 12 | even asphere | -3.812 | 0.536 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 7.993 | 0.062 | air | R12 in the patent |
| 14 | even asphere | 3.212 | 0.477 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.049 | 0.045 | air | R14 in the patent |
| 16 | XY polynomial | 1.822 | 0.461 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | XY polynomial | 0.713 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.217 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -25 | 7.9612E-02 | -4.1699E-02 | 1.7283E-02 | -5.2633E-03 | 1.1361E-03 | -1.6682E-04 | 1.5749E-05 |
| 2 | -9.1444 | 2.6336E-01 | -2.2263E-01 | 2.6504E-01 | -3.0201E-01 | 2.8169E-01 | -1.8892E-01 | 8.2584E-02 |
| 3 | -0.60227 | 6.7970E-02 | 1.1398E-01 | -3.7014E-01 | 5.1257E-01 | 1.4861E+00 | -6.5064E+00 | 1.0032E+01 |
| 4 | 9.9906 | 1.1297E-01 | -1.2790E-01 | 8.0135E-01 | -1.5331E+00 | 8.4713E-01 | 2.0425E+00 | -2.5545E+00 |
| 6 | -0.28588 | 4.8415E-02 | -6.7193E-03 | 1.1140E-01 | -2.8255E-01 | 4.5759E-01 | -3.2524E-01 | 0 |
| 7 | -10 | -1.0430E-01 | -1.5819E-01 | 3.3610E-01 | -7.8443E-01 | 1.8484E+00 | -1.4685E+00 | 1.4465E-01 |
| 8 | -10 | -7.6787E-02 | -2.2557E-01 | 2.1795E-01 | -4.2101E-01 | 1.2541E+00 | -9.0710E-01 | 8.4848E-02 |
| 9 | 0.93006 | -5.2265E-02 | -2.2630E-01 | 5.1495E-01 | -1.5572E+00 | 3.4604E+00 | -4.0398E+00 | 2.1694E+00 |
| 10 | -6.047 | -2.9794E-01 | -7.7693E-02 | -3.1516E-02 | -2.8644E-01 | 1.4613E+00 | -2.0786E+00 | 9.8100E-01 |
| 11 | -1.3135 | -1.9874E-01 | 7.7362E-02 | -9.1215E-02 | 1.0241E-01 | 8.0485E-02 | -1.2627E-01 | 3.6725E-02 |
| 12 | -4.4143 | -1.4755E-01 | 2.9974E-01 | -5.9327E-01 | 8.5653E-01 | -7.9668E-01 | 6.9633E-01 | -5.3497E-01 |
| 13 | 8.3525 | -1.5640E-01 | -8.8320E-01 | 1.4126E+00 | -3.9805E-01 | -1.3005E+00 | 1.9551E+00 | -1.2874E+00 |
| 14 | 1.8899 | 3.5307E-01 | -1.0378E+00 | 1.6062E+00 | -1.5206E+00 | 7.6668E-01 | -1.3067E-01 | -5.1382E-02 |
| 15 | -0.68961 | 8.8212E-01 | -9.1704E-01 | 1.2047E+00 | -1.4594E+00 | 1.1516E+00 | -5.6054E-01 | 1.6365E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -8.5993E-07 | 2.0669E-08 |
| 2 | -2.0603E-02 | 2.1894E-03 |
| 3 | -7.2237E+00 | 1.9792E+00 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -2.7604E-01 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 2.4165E-01 | -4.4109E-02 |
| 13 | 4.2756E-01 | -5.7761E-02 |
| 14 | 2.7170E-02 | -3.5256E-03 |
| 15 | -2.6266E-02 | 1.7813E-03 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -1.2917 | -3.7641 |
| x^4 y^0 | -1.2645E-01 | -1.9148E-01 |
| x^2 y^2 | -2.5261E-01 | -3.8219E-01 |
| x^0 y^4 | -1.2760E-01 | -1.9294E-01 |
| x^6 y^0 | -6.2044E-01 | 1.0472E-01 |
| x^4 y^2 | -1.8645E+00 | 3.1362E-01 |
| x^2 y^4 | -1.8617E+00 | 3.1362E-01 |
| x^0 y^6 | -6.1863E-01 | 1.0694E-01 |
| x^8 y^0 | 1.2137E+00 | -1.8738E-02 |
| x^6 y^2 | 4.8587E+00 | -7.5054E-02 |
| x^4 y^4 | 7.2898E+00 | -1.1122E-01 |
| x^2 y^6 | 4.8544E+00 | -7.4967E-02 |
| x^0 y^8 | 1.2132E+00 | -1.9844E-02 |
| x^10 y^0 | -1.1097E+00 | -1.5590E-02 |
| x^8 y^2 | -5.5494E+00 | -7.7850E-02 |
| x^6 y^4 | -1.1100E+01 | -1.5538E-01 |
| x^4 y^6 | -1.1101E+01 | -1.5634E-01 |
| x^2 y^8 | -5.5494E+00 | -7.8145E-02 |
| x^0 y^10 | -1.1102E+00 | -1.5574E-02 |
| x^12 y^0 | 5.8130E-01 | 1.2179E-02 |
| x^10 y^2 | 3.4873E+00 | 7.3082E-02 |
| x^8 y^4 | 8.7177E+00 | 1.8245E-01 |
| x^6 y^6 | 1.1625E+01 | 2.4335E-01 |
| x^4 y^8 | 8.7189E+00 | 1.8250E-01 |
| x^2 y^10 | 3.4890E+00 | 7.3209E-02 |
| x^0 y^12 | 5.8124E-01 | 1.2282E-02 |
| x^14 y^0 | -1.8071E-01 | -3.9264E-03 |
| x^12 y^2 | -1.2652E+00 | -2.7496E-02 |
| x^10 y^4 | -3.7953E+00 | -8.2491E-02 |
| x^8 y^6 | -6.3256E+00 | -1.3745E-01 |
| x^6 y^8 | -6.3250E+00 | -1.3736E-01 |
| x^4 y^10 | -3.7956E+00 | -8.2341E-02 |
| x^2 y^12 | -1.2649E+00 | -2.7450E-02 |
| x^0 y^14 | -1.8039E-01 | -3.9226E-03 |
| x^16 y^0 | 3.2338E-02 | 6.8211E-04 |
| x^14 y^2 | 2.5887E-01 | 5.4583E-03 |
| x^12 y^4 | 9.0625E-01 | 1.9106E-02 |
| x^10 y^6 | 1.8120E+00 | 3.8233E-02 |
| x^8 y^8 | 2.2653E+00 | 4.7740E-02 |
| x^6 y^10 | 1.8120E+00 | 3.8230E-02 |
| x^4 y^12 | 9.0587E-01 | 1.9084E-02 |
| x^2 y^14 | 2.5843E-01 | 5.4408E-03 |
| x^0 y^16 | 3.2340E-02 | 6.6986E-04 |
| x^18 y^0 | -2.9863E-03 | -6.2634E-05 |
| x^16 y^2 | -2.6862E-02 | -5.6364E-04 |
| x^14 y^4 | -1.0741E-01 | -2.2522E-03 |
| x^12 y^6 | -2.5051E-01 | -5.2510E-03 |
| x^10 y^8 | -3.7583E-01 | -7.8910E-03 |
| x^8 y^10 | -3.7581E-01 | -7.8922E-03 |
| x^6 y^12 | -2.5092E-01 | -5.2547E-03 |
| x^4 y^14 | -1.0736E-01 | -2.2758E-03 |
| x^2 y^16 | -2.7143E-02 | -5.7182E-04 |
| x^0 y^18 | -3.0706E-03 | -6.0808E-05 |
| x^20 y^0 | 1.0470E-04 | 2.3950E-06 |
| x^18 y^2 | 1.0352E-03 | 2.3933E-05 |
| x^16 y^4 | 4.6028E-03 | 1.0736E-04 |
| x^14 y^6 | 1.2348E-02 | 2.8501E-04 |
| x^12 y^8 | 2.1466E-02 | 5.0026E-04 |
| x^10 y^10 | 2.5826E-02 | 6.0427E-04 |
| x^8 y^12 | 2.1665E-02 | 4.9889E-04 |
| x^6 y^14 | 1.2462E-02 | 2.8755E-04 |
| x^4 y^16 | 4.6203E-03 | 1.1239E-04 |
| x^2 y^18 | 1.2040E-03 | 2.6720E-05 |
| x^0 y^20 | 1.2221E-04 | 2.3405E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.399 | mm | 0.0272 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 6.498 | mm | 0.052 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.457 | mm | 0.0357 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.44 | mm | 0.0275 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.703 | mm | 0.0456 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -4.651 | mm | 0.0372 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.508 | mm | 0.0121 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.287 | mm | 0.0183 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.47) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.685, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.151 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.151.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent's text labels some columns of the XY table with wrong powers (x^6 y^6 where x^4 y^8
  belongs, x^4 y^8 where x^2 y^10 belongs, x^2 y^10 where x^0 y^12 belongs and so on). The columns
  follow the regular order of the powers, so the terms were taken in that order.
- The stop lies 0.083 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 6.556), `f_element5` (calculated -5.759): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
