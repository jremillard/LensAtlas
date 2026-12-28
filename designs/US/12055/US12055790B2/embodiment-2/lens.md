# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US12055790B2/embodiment-2
- source: US12055790B2
- example: Embodiment 2, tables 4, 5, 6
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.25), (53.43, 0), (54.177, 46.0963).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.598 | 0.529 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 9.132 | 0.751 | air | R2 in the patent |
| 3 | even asphere | 2.707 | 0.307 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 4.557 | 0.321 | air | R4 in the patent |
| 5 | sphere | infinity | -0.042 | air | S1 in the patent, stop |
| 6 | even asphere | 3.339 | 0.405 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | 6.166 | 0.049 | air | R6 in the patent |
| 8 | even asphere | 3.457 | 0.605 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.91 | 0.173 | air | R8 in the patent |
| 10 | even asphere | -7.647 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 7.025 | 0.133 | air | R10 in the patent |
| 12 | even asphere | -5.479 | 0.566 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 6.61 | 0.057 | air | R12 in the patent |
| 14 | XY polynomial | 3.194 | 0.567 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | XY polynomial | -1.027 | 0.043 | air | R14 in the patent |
| 16 | even asphere | 1.726 | 0.459 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | even asphere | 0.679 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.225 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -25 | 1.0612E-01 | -6.0750E-02 | 2.9945E-02 | -1.1115E-02 | 2.9641E-03 | -5.4908E-04 | 6.6984E-05 |
| 2 | 10 | 3.1464E-01 | -2.5118E-01 | 2.8470E-01 | -2.3436E-01 | 1.4344E-01 | -5.1957E-02 | 7.4815E-03 |
| 3 | -0.1601 | 9.9212E-02 | -8.2841E-02 | 6.6513E-01 | -1.7788E+00 | 2.7638E+00 | -2.2568E+00 | 6.7361E-01 |
| 4 | 10 | 1.4326E-01 | 8.6328E-02 | 1.9084E-01 | -3.4229E-01 | 9.6615E-01 | -1.1566E+00 | 0 |
| 6 | -3.3327 | 2.7890E-02 | 1.1135E-01 | -3.7553E-01 | 7.4008E-01 | -6.6706E-01 | 0 | 0 |
| 7 | -10 | -2.6937E-01 | -1.9420E-02 | 9.6076E-02 | -2.5629E-02 | 8.2091E-01 | -9.4427E-01 | 0 |
| 8 | -10 | -1.7836E-01 | -6.3776E-02 | -1.7144E-01 | 7.0656E-01 | -1.8249E-01 | -2.7664E-01 | 1.0560E-01 |
| 9 | 0.85735 | -2.9962E-02 | -3.5622E-01 | 1.1420E+00 | -3.0212E+00 | 5.2161E+00 | -4.7940E+00 | 1.8353E+00 |
| 10 | -10 | -2.8924E-01 | -2.0617E-01 | -2.5360E-02 | 3.9923E-02 | 1.8257E+00 | -3.0102E+00 | 1.3490E+00 |
| 11 | 5.2206 | -1.8247E-01 | 5.4857E-02 | -1.3060E-03 | -3.7657E-01 | 1.0828E+00 | -1.1105E+00 | 4.9882E-01 |
| 12 | -1.1847 | -1.4130E-01 | 2.8801E-01 | 1.3781E-01 | -1.5126E+00 | 2.5195E+00 | -1.9104E+00 | 7.0492E-01 |
| 13 | 1.759 | -2.6397E-02 | -1.5283E+00 | 3.3713E+00 | -4.1135E+00 | 3.2552E+00 | -1.6775E+00 | 5.2335E-01 |
| 16 | -1.2281 | -2.0080E-01 | -3.3259E-01 | 7.9186E-01 | -7.9715E-01 | 4.5768E-01 | -1.5934E-01 | 3.3543E-02 |
| 17 | -3.4938 | -1.9577E-01 | 1.5151E-01 | -8.6276E-02 | 3.3201E-02 | -8.3485E-03 | 1.3324E-03 | -1.2782E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.8215E-06 | 1.5488E-07 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -8.4032E-02 | 0 |
| 12 | -1.0312E-01 | 0 |
| 13 | -8.1942E-02 | 3.7000E-03 |
| 16 | -3.9664E-03 | 2.0416E-04 |
| 17 | 6.4985E-06 | -1.2463E-07 |

| term | surface 14 | surface 15 |
|---|---|---|
| K | 2.2537 | -0.69268 |
| x^4 y^0 | 3.8065E-01 | 7.4006E-01 |
| x^2 y^2 | 7.6064E-01 | 1.4790E+00 |
| x^0 y^4 | 3.8056E-01 | 7.4016E-01 |
| x^6 y^0 | -1.3455E+00 | -6.4220E-01 |
| x^4 y^2 | -4.0394E+00 | -1.9279E+00 |
| x^2 y^4 | -4.0346E+00 | -1.9241E+00 |
| x^0 y^6 | -1.3463E+00 | -6.4393E-01 |
| x^8 y^0 | 2.3475E+00 | 8.8444E-01 |
| x^6 y^2 | 9.3933E+00 | 3.5389E+00 |
| x^4 y^4 | 1.4093E+01 | 5.3099E+00 |
| x^2 y^6 | 9.3858E+00 | 3.5362E+00 |
| x^0 y^8 | 2.3476E+00 | 8.8549E-01 |
| x^10 y^0 | -2.5302E+00 | -1.2066E+00 |
| x^8 y^2 | -1.2651E+01 | -6.0321E+00 |
| x^6 y^4 | -2.5309E+01 | -1.2068E+01 |
| x^4 y^6 | -2.5304E+01 | -1.2067E+01 |
| x^2 y^8 | -1.2649E+01 | -6.0329E+00 |
| x^0 y^10 | -2.5299E+00 | -1.2064E+00 |
| x^12 y^0 | 1.6416E+00 | 1.0108E+00 |
| x^10 y^2 | 9.8500E+00 | 6.0645E+00 |
| x^8 y^4 | 2.4625E+01 | 1.5161E+01 |
| x^6 y^6 | 3.2831E+01 | 2.0214E+01 |
| x^4 y^8 | 2.4627E+01 | 1.5163E+01 |
| x^2 y^10 | 9.8523E+00 | 6.0653E+00 |
| x^0 y^12 | 1.6418E+00 | 1.0108E+00 |
| x^14 y^0 | -6.2079E-01 | -5.0495E-01 |
| x^12 y^2 | -4.3456E+00 | -3.5349E+00 |
| x^10 y^4 | -1.3036E+01 | -1.0604E+01 |
| x^8 y^6 | -2.1726E+01 | -1.7673E+01 |
| x^6 y^8 | -2.1728E+01 | -1.7674E+01 |
| x^4 y^10 | -1.3038E+01 | -1.0604E+01 |
| x^2 y^12 | -4.3455E+00 | -3.5347E+00 |
| x^0 y^14 | -6.2081E-01 | -5.0506E-01 |
| x^16 y^0 | 1.2102E-01 | 1.4932E-01 |
| x^14 y^2 | 9.6786E-01 | 1.1945E+00 |
| x^12 y^4 | 3.3878E+00 | 4.1810E+00 |
| x^10 y^6 | 6.7757E+00 | 8.3625E+00 |
| x^8 y^8 | 8.4725E+00 | 1.0452E+01 |
| x^6 y^10 | 6.7733E+00 | 8.3623E+00 |
| x^4 y^12 | 3.3869E+00 | 4.1800E+00 |
| x^2 y^14 | 9.6658E-01 | 1.1943E+00 |
| x^0 y^16 | 1.2089E-01 | 1.4933E-01 |
| x^18 y^0 | -7.3415E-03 | -2.4197E-02 |
| x^16 y^2 | -6.6237E-02 | -2.1776E-01 |
| x^14 y^4 | -2.6457E-01 | -8.7102E-01 |
| x^12 y^6 | -6.1847E-01 | -2.0321E+00 |
| x^10 y^8 | -9.2509E-01 | -3.0487E+00 |
| x^8 y^10 | -9.2673E-01 | -3.0486E+00 |
| x^6 y^12 | -6.1731E-01 | -2.0324E+00 |
| x^4 y^14 | -2.6551E-01 | -8.7175E-01 |
| x^2 y^16 | -6.6742E-02 | -2.1772E-01 |
| x^0 y^18 | -7.3633E-03 | -2.4202E-02 |
| x^20 y^0 | -5.4787E-04 | 1.6586E-03 |
| x^18 y^2 | -5.3521E-03 | 1.6594E-02 |
| x^16 y^4 | -2.4382E-02 | 7.4675E-02 |
| x^14 y^6 | -6.4345E-02 | 1.9891E-01 |
| x^12 y^8 | -1.1473E-01 | 3.4831E-01 |
| x^10 y^10 | -1.3615E-01 | 4.1807E-01 |
| x^8 y^12 | -1.1374E-01 | 3.4826E-01 |
| x^6 y^14 | -6.3459E-02 | 1.9935E-01 |
| x^4 y^16 | -2.3872E-02 | 7.5008E-02 |
| x^2 y^18 | -4.7652E-03 | 1.6632E-02 |
| x^0 y^20 | -5.2648E-04 | 1.6625E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.646 | mm | 0.0292 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 9.377 | mm | 0.075 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 12.688 | mm | 0.102 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 2.346 | mm | 0.0188 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.297 | mm | 0.0424 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -5.396 | mm | 0.0432 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.494 | mm | 0.012 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.21 | mm | 0.0177 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.25) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.43, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.177, 46.0963) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.198 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.198.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.042 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 9.463), `f_element5` (calculated -5.349): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
