# Wide-angle lens with freeform surfaces, 8 elements, 2.07 mm, f/2

- lens: US11947188B2/embodiment-3
- source: US11947188B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 2
- half_field_deg: 60.905
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens
including eight lenses of −+++−−+− or −−++−++− refractive powers". It has 8 elements with 2 freeform
surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal length is 2.07 mm at f/2,
with a half field of 60.905 degrees toward the corner of the image. The free form corrects the
distortion of the rectangular image, so x, y and the diagonal are different.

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
- Entrance pupil diameter 1.033.
- Fields, field angle in deg as (x, y): (0, 0), (0, 39.515), (49.46, 0), (55.1776, 47.1552).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -11.8 | 0.337 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 2.204 | 0.454 | air | R2 in the patent |
| 3 | sphere | infinity | -0.097 | air | S1 in the patent, stop |
| 4 | even asphere | 2.395 | 0.174 | 1.5444 / 55.82 | R3 in the patent, element 2 |
| 5 | even asphere | 2.019 | 0.05 | air | R4 in the patent |
| 6 | even asphere | 2.086 | 0.25 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -2.791 | 0.058 | air | R6 in the patent |
| 8 | even asphere | -3.404 | 0.338 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | -2.172 | 0.051 | air | R8 in the patent |
| 10 | even asphere | 3.37 | 0.22 | 1.6613 / 20.37 | R9 in the patent, element 5 |
| 11 | even asphere | 2.045 | 0.162 | air | R10 in the patent |
| 12 | even asphere | 7.306 | 0.565 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | even asphere | -3.136 | 0.185 | air | R12 in the patent |
| 14 | even asphere | -1.518 | 0.691 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | -0.875 | 0.032 | air | R14 in the patent |
| 16 | XY polynomial | 1.717 | 0.537 | 1.6449 / 22.54 | R15 in the patent, element 8 |
| 17 | XY polynomial | 0.78 | 0.498 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.428 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -736.66 | 2.9299E-01 | -3.7871E-01 | 3.0983E-01 | -2.0734E-01 | 8.3402E-02 | -1.9579E-02 | 9.2644E-03 |
| 2 | -2.5129 | 6.4750E-01 | -3.5301E-01 | -2.3252E+00 | 1.9745E+01 | -7.0617E+01 | 1.2540E+02 | -9.6259E+01 |
| 4 | 4.8509 | 2.1830E-01 | -9.1699E-01 | 4.6294E+00 | -1.5340E+01 | 3.2837E+01 | -3.3094E+01 | -1.3986E+00 |
| 5 | -0.76649 | -1.5852E-02 | -1.9127E-02 | 1.2583E-02 | 9.5200E-02 | 2.0275E-01 | 2.9681E-01 | 1.3132E-02 |
| 6 | -0.97674 | -1.2552E-02 | -9.4146E-03 | -6.3559E-04 | 2.1337E-02 | 2.3744E-02 | 4.1055E-02 | 1.1933E-01 |
| 7 | -36.209 | 6.5262E-02 | 2.9838E-01 | -2.8659E-01 | -3.4353E-01 | 6.7466E-01 | 2.0188E+00 | -3.1766E+00 |
| 8 | -42.895 | 1.8578E-01 | -5.8694E-02 | -3.7824E-01 | 1.4150E-01 | 4.3886E-01 | -2.8126E-01 | -1.5155E+00 |
| 9 | 0.27671 | -1.4012E-01 | 6.0084E-01 | -2.9960E+00 | 5.8908E+00 | -6.3114E+00 | 2.0603E+00 | 4.8505E-01 |
| 10 | -17.357 | -5.2969E-01 | 1.3702E+00 | -4.6645E+00 | 8.6583E+00 | -1.1322E+01 | 8.1382E+00 | -1.8987E+00 |
| 11 | -0.55651 | -4.9837E-01 | 1.0430E+00 | -2.3970E+00 | 3.2510E+00 | -2.7339E+00 | 1.2919E+00 | -2.2602E-01 |
| 12 | -34.839 | -1.8385E-01 | 4.0978E-01 | -7.8400E-01 | 1.0953E+00 | -1.0190E+00 | 5.4930E-01 | -1.1566E-01 |
| 13 | 3.4818 | 5.1069E-02 | -6.7869E-01 | 2.7795E+00 | -6.9816E+00 | 1.0083E+01 | -8.7468E+00 | 4.6053E+00 |
| 14 | 0.037474 | 3.9037E-01 | -6.8811E-01 | 1.7233E+00 | -3.1588E+00 | 3.1661E+00 | -1.7163E+00 | 4.6726E-01 |
| 15 | -2.4138 | 2.5911E-02 | 6.4941E-02 | -3.0480E-01 | 7.8319E-01 | -1.0024E+00 | 6.5363E-01 | -2.0955E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.3931E-03 | 6.6401E-04 |
| 2 | -5.3904E+00 | 3.4921E+01 |
| 4 | -1.0345E+01 | 5.4304E+01 |
| 5 | -1.0525E+00 | -3.5070E+00 |
| 6 | -1.8833E-01 | -2.5905E+00 |
| 7 | 2.4600E+00 | -1.1478E+01 |
| 8 | 3.0528E+00 | -4.5742E+00 |
| 9 | -4.3451E-01 | 3.1052E+00 |
| 10 | 5.5081E-01 | 5.7115E-01 |
| 11 | 1.3483E-02 | 3.6954E-03 |
| 12 | 1.1749E-03 | -3.4855E-03 |
| 13 | -1.3688E+00 | 1.7907E-01 |
| 14 | -4.5851E-02 | -2.0647E-04 |
| 15 | 2.5961E-02 | 1.9415E-04 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -12.265 | -4.3073 |
| x^4 y^0 | -6.7337E-02 | -1.4990E-01 |
| x^2 y^2 | -1.3552E-01 | -2.9886E-01 |
| x^0 y^4 | -6.7391E-02 | -1.4997E-01 |
| x^6 y^0 | -3.7603E-01 | 9.5281E-02 |
| x^4 y^2 | -1.1274E+00 | 2.8560E-01 |
| x^2 y^4 | -1.1264E+00 | 2.8582E-01 |
| x^0 y^6 | -3.7594E-01 | 9.5194E-02 |
| x^8 y^0 | 8.2787E-01 | -5.0782E-02 |
| x^6 y^2 | 3.3112E+00 | -2.0313E-01 |
| x^4 y^4 | 4.9698E+00 | -3.0470E-01 |
| x^2 y^6 | 3.3116E+00 | -2.0304E-01 |
| x^0 y^8 | 8.2785E-01 | -5.0791E-02 |
| x^10 y^0 | -1.2668E+00 | 2.0731E-02 |
| x^8 y^2 | -6.3344E+00 | 1.0366E-01 |
| x^6 y^4 | -1.2667E+01 | 2.0731E-01 |
| x^4 y^6 | -1.2667E+01 | 2.0735E-01 |
| x^2 y^8 | -6.3343E+00 | 1.0368E-01 |
| x^0 y^10 | -1.2668E+00 | 2.0730E-02 |
| x^12 y^0 | 1.3321E+00 | -6.4987E-03 |
| x^10 y^2 | 7.9926E+00 | -3.8989E-02 |
| x^8 y^4 | 1.9982E+01 | -9.7478E-02 |
| x^6 y^6 | 2.6643E+01 | -1.2996E-01 |
| x^4 y^8 | 1.9982E+01 | -9.7465E-02 |
| x^2 y^10 | 7.9925E+00 | -3.8986E-02 |
| x^0 y^12 | 1.3321E+00 | -6.4987E-03 |
| x^14 y^0 | -9.3246E-01 | 1.4728E-03 |
| x^12 y^2 | -6.5272E+00 | 1.0311E-02 |
| x^10 y^4 | -1.9582E+01 | 3.0931E-02 |
| x^8 y^6 | -3.2636E+01 | 5.1555E-02 |
| x^6 y^8 | -3.2636E+01 | 5.1555E-02 |
| x^4 y^10 | -1.9582E+01 | 3.0934E-02 |
| x^2 y^12 | -6.5273E+00 | 1.0310E-02 |
| x^0 y^14 | -9.3247E-01 | 1.4729E-03 |
| x^16 y^0 | 4.0036E-01 | -2.2038E-04 |
| x^14 y^2 | 3.2029E+00 | -1.7631E-03 |
| x^12 y^4 | 1.1210E+01 | -6.1709E-03 |
| x^10 y^6 | 2.2420E+01 | -1.2342E-02 |
| x^8 y^8 | 2.8025E+01 | -1.5427E-02 |
| x^6 y^10 | 2.2421E+01 | -1.2341E-02 |
| x^4 y^12 | 1.1210E+01 | -6.1705E-03 |
| x^2 y^14 | 3.2030E+00 | -1.7637E-03 |
| x^0 y^16 | 4.0035E-01 | -2.2038E-04 |
| x^18 y^0 | -9.3114E-02 | 1.9141E-05 |
| x^16 y^2 | -8.3799E-01 | 1.7228E-04 |
| x^14 y^4 | -3.3520E+00 | 6.8908E-04 |
| x^12 y^6 | -7.8214E+00 | 1.6078E-03 |
| x^10 y^8 | -1.1733E+01 | 2.4115E-03 |
| x^8 y^10 | -1.1732E+01 | 2.4116E-03 |
| x^6 y^12 | -7.8213E+00 | 1.6078E-03 |
| x^4 y^14 | -3.3519E+00 | 6.8877E-04 |
| x^2 y^16 | -8.3791E-01 | 1.7174E-04 |
| x^0 y^18 | -9.3111E-02 | 1.9146E-05 |
| x^20 y^0 | 8.9133E-03 | -7.1835E-07 |
| x^18 y^2 | 8.9163E-02 | -7.2035E-06 |
| x^16 y^4 | 4.0121E-01 | -3.2399E-05 |
| x^14 y^6 | 1.0696E+00 | -8.6372E-05 |
| x^12 y^8 | 1.8717E+00 | -1.5126E-04 |
| x^10 y^10 | 2.2461E+00 | -1.8153E-04 |
| x^8 y^12 | 1.8720E+00 | -1.5119E-04 |
| x^6 y^14 | 1.0699E+00 | -8.6531E-05 |
| x^4 y^16 | 4.0135E-01 | -3.2563E-05 |
| x^2 y^18 | 8.9236E-02 | -7.5232E-06 |
| x^0 y^20 | 8.9175E-03 | -7.1516E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.00828 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.37 | mm | 0.027 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -28.14 | mm | 0.225 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.22 | mm | 0.0178 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 10.01 | mm | 0.0801 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.33 | mm | 0.0666 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 4.09 | mm | 0.0327 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 2.74 | mm | 0.0219 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.84 | mm | 0.0227 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 39.515) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (49.46, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (55.1776, 47.1552) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.143 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.143.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.097 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element5` (calculated -8.422): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.555 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
