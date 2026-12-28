# Wide-angle lens with freeform surfaces, 7 elements, 1.77 mm, f/1.95

- lens: US11835685B2/embodiment-1
- source: US11835685B2
- example: Embodiment 1, tables 1, 2, 3
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 1.95
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd., from the patent "Camera optical lens". It has 7
elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.77 mm at f/1.95, with a half field of 60 degrees toward the corner of the image. The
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
- Entrance pupil diameter 0.908.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.415), (53.68, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.057 | 0.681 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | -6.754 | 0.111 | air | R2 in the patent |
| 3 | even asphere | 3.604 | 0.375 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 4 | even asphere | 2.611 | 0.599 | air | R4 in the patent |
| 5 | sphere | infinity | -0.059 | air | S1 in the patent, stop |
| 6 | even asphere | 2.726 | 0.807 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -1.921 | 0.253 | air | R6 in the patent |
| 8 | even asphere | 25.076 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 3.558 | 0.089 | air | R8 in the patent |
| 10 | even asphere | -15.659 | 0.594 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | 67.78 | 0.1 | air | R10 in the patent |
| 12 | even asphere | 17.251 | 0.594 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -0.944 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 1.111 | 0.364 | 1.6153 / 26 | R13 in the patent, element 7 |
| 15 | even asphere | 0.598 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.441 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 6.2811 | 5.5749E-01 | -1.8613E+00 | 6.1738E+00 | -1.5530E+01 | 2.7089E+01 | -3.1060E+01 | 2.2217E+01 |
| 4 | -5.3718 | 2.0993E-01 | -3.6418E-01 | 3.0661E+00 | -1.3581E+01 | 3.9753E+01 | -7.4372E+01 | 8.6066E+01 |
| 6 | -9.4335 | 7.9344E-02 | 3.2910E-02 | -4.2277E-01 | 1.0415E+00 | -1.3142E+00 | 4.1388E-01 | 0 |
| 7 | 2.7355 | -5.1055E-02 | 1.9010E-02 | 7.0099E-01 | -3.8479E+00 | 1.1883E+01 | -2.3025E+01 | 2.7161E+01 |
| 8 | -10 | -4.0457E-01 | 4.7044E-01 | -1.3287E+00 | 3.5190E+00 | -7.2428E+00 | 1.0436E+01 | -1.0160E+01 |
| 9 | -10 | -2.3998E-01 | 1.1446E-01 | 4.5016E-01 | -1.4219E+00 | 2.0833E+00 | -1.8030E+00 | 9.5428E-01 |
| 10 | 10 | 2.6706E-02 | -4.4587E-01 | 1.6802E+00 | -3.2003E+00 | 3.4971E+00 | -2.2100E+00 | 7.5552E-01 |
| 11 | -10 | 8.7437E-02 | -7.8323E-01 | 1.4094E+00 | -2.0789E+00 | 2.3329E+00 | -1.7434E+00 | 7.9801E-01 |
| 12 | -10 | 3.4885E-01 | -9.2965E-01 | 1.5160E+00 | -1.8103E+00 | 1.4867E+00 | -8.1001E-01 | 2.7574E-01 |
| 13 | -0.75694 | 5.2861E-01 | -8.2059E-01 | 1.5080E+00 | -1.7418E+00 | 1.2440E+00 | -5.6394E-01 | 1.5891E-01 |
| 14 | -2.0337 | -3.5947E-01 | 1.5586E-01 | 4.3583E-02 | -9.7529E-02 | 6.0023E-02 | -2.0372E-02 | 4.0028E-03 |
| 15 | -3.0471 | -2.0755E-01 | 1.4519E-01 | -6.8336E-02 | 2.0886E-02 | -3.9368E-03 | 3.8016E-04 | -2.0139E-06 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -8.9423E+00 | 1.5345E+00 |
| 4 | -5.5855E+01 | 1.5450E+01 |
| 6 | 0 | 0 |
| 7 | -1.7639E+01 | 4.7749E+00 |
| 8 | 5.8898E+00 | -1.4905E+00 |
| 9 | -2.9024E-01 | 3.9360E-02 |
| 10 | -1.0892E-01 | 0 |
| 11 | -1.9966E-01 | 2.0749E-02 |
| 12 | -5.2360E-02 | 4.2010E-03 |
| 13 | -2.5347E-02 | 1.7440E-03 |
| 14 | -4.2133E-04 | 1.8233E-05 |
| 15 | -2.9537E-06 | 1.8702E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -20 | 10 |
| x^4 y^0 | 1.0071E-01 | 9.3669E-01 |
| x^2 y^2 | 2.0180E-01 | 1.8757E+00 |
| x^0 y^4 | 1.0115E-01 | 9.3883E-01 |
| x^6 y^0 | -6.0031E-02 | -2.1360E+00 |
| x^4 y^2 | -1.8021E-01 | -6.4169E+00 |
| x^2 y^4 | -1.8076E-01 | -6.4176E+00 |
| x^0 y^6 | -6.0603E-02 | -2.1448E+00 |
| x^8 y^0 | 2.6504E-02 | 5.2462E+00 |
| x^6 y^2 | 1.0595E-01 | 2.1015E+01 |
| x^4 y^4 | 1.5905E-01 | 3.1505E+01 |
| x^2 y^6 | 1.0653E-01 | 2.1018E+01 |
| x^0 y^8 | 2.6742E-02 | 5.2601E+00 |
| x^10 y^0 | -7.9194E-03 | -1.0259E+01 |
| x^8 y^2 | -3.9572E-02 | -5.1344E+01 |
| x^6 y^4 | -7.9067E-02 | -1.0268E+02 |
| x^4 y^6 | -7.9283E-02 | -1.0266E+02 |
| x^2 y^8 | -3.9623E-02 | -5.1372E+01 |
| x^0 y^10 | -7.9265E-03 | -1.0263E+01 |
| x^12 y^0 | 1.5701E-03 | 1.3944E+01 |
| x^10 y^2 | 9.4217E-03 | 8.3687E+01 |
| x^8 y^4 | 2.3545E-02 | 2.0918E+02 |
| x^6 y^6 | 3.1382E-02 | 2.7899E+02 |
| x^4 y^8 | 2.3565E-02 | 2.0926E+02 |
| x^2 y^10 | 9.3438E-03 | 8.3732E+01 |
| x^0 y^12 | 1.5558E-03 | 1.3932E+01 |
| x^14 y^0 | -1.9567E-04 | -1.2320E+01 |
| x^12 y^2 | -1.3703E-03 | -8.6239E+01 |
| x^10 y^4 | -4.1175E-03 | -2.5858E+02 |
| x^8 y^6 | -6.8550E-03 | -4.3122E+02 |
| x^6 y^8 | -6.8522E-03 | -4.3108E+02 |
| x^4 y^10 | -4.0981E-03 | -2.5885E+02 |
| x^2 y^12 | -1.3696E-03 | -8.6199E+01 |
| x^0 y^14 | -1.9522E-04 | -1.2316E+01 |
| x^16 y^0 | 1.3751E-05 | 6.6886E+00 |
| x^14 y^2 | 1.0984E-04 | 5.3499E+01 |
| x^12 y^4 | 3.8522E-04 | 1.8722E+02 |
| x^10 y^6 | 7.7261E-04 | 3.7462E+02 |
| x^8 y^8 | 9.6232E-04 | 4.6789E+02 |
| x^6 y^10 | 7.6645E-04 | 3.7464E+02 |
| x^4 y^12 | 3.9066E-04 | 1.8716E+02 |
| x^2 y^14 | 1.1845E-04 | 5.3454E+01 |
| x^0 y^16 | 1.4774E-05 | 6.6972E+00 |
| x^18 y^0 | -4.1029E-07 | -1.9998E+00 |
| x^16 y^2 | -3.6553E-06 | -1.7991E+01 |
| x^14 y^4 | -1.4644E-05 | -7.2067E+01 |
| x^12 y^6 | -3.4081E-05 | -1.6824E+02 |
| x^10 y^8 | -5.2091E-05 | -2.5210E+02 |
| x^8 y^10 | -5.0611E-05 | -2.5188E+02 |
| x^6 y^12 | -3.3588E-05 | -1.6846E+02 |
| x^4 y^14 | -1.7416E-05 | -7.1642E+01 |
| x^2 y^16 | -4.5644E-06 | -1.8083E+01 |
| x^0 y^18 | -5.9617E-07 | -2.0004E+00 |
| x^20 y^0 | 0 | 2.4778E-01 |
| x^18 y^2 | 0 | 2.4758E+00 |
| x^16 y^4 | 0 | 1.1189E+01 |
| x^14 y^6 | 0 | 2.9881E+01 |
| x^12 y^8 | 0 | 5.2248E+01 |
| x^10 y^10 | 0 | 6.2538E+01 |
| x^8 y^12 | 0 | 5.2194E+01 |
| x^6 y^14 | 0 | 2.9994E+01 |
| x^4 y^16 | 0 | 1.0991E+01 |
| x^2 y^18 | 0 | 2.5551E+00 |
| x^0 y^20 | 0 | 2.4379E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -5.71 | mm | 0.0457 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -16.296 | mm | 0.13 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.2 | mm | 0.051 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -6.07 | mm | 0.0486 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -23.231 | mm | 0.186 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.658 | mm | 0.0133 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.877 | mm | 0.023 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.415) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.68, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.039 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.039.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.059 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -16.45), `f_element4` (calculated -6.125): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
