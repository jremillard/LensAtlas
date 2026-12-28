# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US12105257B2/embodiment-2
- source: US12105257B2
- example: Embodiment 2, tables 4, 5, 6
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

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal
length is 1.8 mm at f/1.8, with a half field of 60 degrees toward the corner of the image. The free
form corrects the distortion of the rectangular image, so x, y and the diagonal are different.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.19), (53.48, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.7 | 0.585 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 8.471 | 0.748 | air | R2 in the patent |
| 3 | even asphere | 2.138 | 0.305 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 2.836 | 0.376 | air | R4 in the patent |
| 5 | sphere | infinity | -0.067 | air | S1 in the patent, stop |
| 6 | even asphere | 2.672 | 0.487 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -14.862 | 0.102 | air | R6 in the patent |
| 8 | even asphere | 18.566 | 0.491 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.844 | 0.115 | air | R8 in the patent |
| 10 | even asphere | -13.906 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 4.656 | 0.143 | air | R10 in the patent |
| 12 | even asphere | -4.3 | 0.563 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 7.367 | 0.054 | air | R12 in the patent |
| 14 | XY polynomial | 3.214 | 0.538 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | XY polynomial | -1.024 | 0.04 | air | R14 in the patent |
| 16 | even asphere | 1.759 | 0.463 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | even asphere | 0.685 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.208 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -24.734 | 8.9026E-02 | -4.8625E-02 | 2.2708E-02 | -7.9577E-03 | 1.9924E-03 | -3.4150E-04 | 3.7839E-05 |
| 2 | 9.9956 | 2.7578E-01 | -2.2361E-01 | 2.2854E-01 | -1.5938E-01 | 7.2056E-02 | -1.6725E-02 | 1.1946E-03 |
| 3 | -1.2335 | 1.0303E-01 | -9.2915E-02 | 5.7472E-01 | -1.4772E+00 | 2.2143E+00 | -1.7276E+00 | 4.8435E-01 |
| 4 | 6.7897 | 1.1020E-01 | 1.8195E-02 | 2.9215E-01 | -6.9639E-01 | 1.4058E+00 | -1.2944E+00 | 0 |
| 6 | -2.4474 | 3.9676E-02 | 5.4007E-02 | -1.8845E-01 | 3.8548E-01 | -3.5167E-01 | 0 | 0 |
| 7 | 10 | -1.5189E-01 | -1.6501E-01 | 6.2341E-01 | -1.4053E+00 | 2.1944E+00 | -1.3535E+00 | 0 |
| 8 | -9.9724 | -1.2705E-01 | -1.3554E-01 | -1.4822E-01 | 1.1025E+00 | -2.0412E+00 | 2.2345E+00 | -9.6094E-01 |
| 9 | 0.96902 | -1.6541E-02 | -4.7146E-01 | 1.4817E+00 | -3.3988E+00 | 5.2011E+00 | -4.5595E+00 | 1.7649E+00 |
| 10 | -7.2395 | -2.5928E-01 | -5.5328E-01 | 1.5692E+00 | -3.1369E+00 | 4.7139E+00 | -4.2274E+00 | 1.5677E+00 |
| 11 | -9.8492 | -1.3586E-01 | -2.9636E-01 | 9.8590E-01 | -1.8297E+00 | 2.2570E+00 | -1.6204E+00 | 6.0476E-01 |
| 12 | -3.4621 | -5.9095E-02 | 2.1644E-03 | 4.2513E-01 | -1.4596E+00 | 2.2579E+00 | -1.7562E+00 | 6.7881E-01 |
| 13 | -4.8778 | -1.7647E-02 | -1.4700E+00 | 2.8951E+00 | -2.8234E+00 | 1.3190E+00 | 8.4160E-02 | -4.3532E-01 |
| 16 | -1.3711 | -2.0935E-01 | -3.0772E-01 | 7.2712E-01 | -6.9469E-01 | 3.7421E-01 | -1.2238E-01 | 2.4470E-02 |
| 17 | -3.6491 | -1.8343E-01 | 1.2479E-01 | -5.7799E-02 | 1.5803E-02 | -1.9963E-03 | -9.0176E-05 | 6.4427E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.4327E-06 | 6.8907E-08 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -9.0949E-02 | 0 |
| 12 | -1.0462E-01 | 0 |
| 13 | 2.0319E-01 | -3.1763E-02 |
| 16 | -2.8155E-03 | 1.4686E-04 |
| 17 | -7.9497E-06 | 3.4121E-07 |

| term | surface 14 | surface 15 |
|---|---|---|
| K | 2.305 | -0.68969 |
| x^4 y^0 | 3.8001E-01 | 7.5051E-01 |
| x^2 y^2 | 7.5878E-01 | 1.4996E+00 |
| x^0 y^4 | 3.8024E-01 | 7.5053E-01 |
| x^6 y^0 | -1.3431E+00 | -6.3964E-01 |
| x^4 y^2 | -4.0281E+00 | -1.9176E+00 |
| x^2 y^4 | -4.0291E+00 | -1.9183E+00 |
| x^0 y^6 | -1.3440E+00 | -6.3996E-01 |
| x^8 y^0 | 2.3479E+00 | 8.8449E-01 |
| x^6 y^2 | 9.3915E+00 | 3.5380E+00 |
| x^4 y^4 | 1.4089E+01 | 5.3067E+00 |
| x^2 y^6 | 9.3922E+00 | 3.5385E+00 |
| x^0 y^8 | 2.3485E+00 | 8.8451E-01 |
| x^10 y^0 | -2.5305E+00 | -1.2070E+00 |
| x^8 y^2 | -1.2652E+01 | -6.0346E+00 |
| x^6 y^4 | -2.5308E+01 | -1.2070E+01 |
| x^4 y^6 | -2.5304E+01 | -1.2069E+01 |
| x^2 y^8 | -1.2652E+01 | -6.0345E+00 |
| x^0 y^10 | -2.5304E+00 | -1.2068E+00 |
| x^12 y^0 | 1.6416E+00 | 1.0106E+00 |
| x^10 y^2 | 9.8498E+00 | 6.0639E+00 |
| x^8 y^4 | 2.4625E+01 | 1.5159E+01 |
| x^6 y^6 | 3.2832E+01 | 2.0213E+01 |
| x^4 y^8 | 2.4625E+01 | 1.5160E+01 |
| x^2 y^10 | 9.8500E+00 | 6.0639E+00 |
| x^0 y^12 | 1.6416E+00 | 1.0107E+00 |
| x^14 y^0 | -6.2079E-01 | -5.0498E-01 |
| x^12 y^2 | -4.3457E+00 | -3.5349E+00 |
| x^10 y^4 | -1.3037E+01 | -1.0605E+01 |
| x^8 y^6 | -2.1727E+01 | -1.7674E+01 |
| x^6 y^8 | -2.1728E+01 | -1.7674E+01 |
| x^4 y^10 | -1.3037E+01 | -1.0605E+01 |
| x^2 y^12 | -4.3457E+00 | -3.5350E+00 |
| x^0 y^14 | -6.2082E-01 | -5.0499E-01 |
| x^16 y^0 | 1.2099E-01 | 1.4932E-01 |
| x^14 y^2 | 9.6795E-01 | 1.1946E+00 |
| x^12 y^4 | 3.3878E+00 | 4.1811E+00 |
| x^10 y^6 | 6.7756E+00 | 8.3623E+00 |
| x^8 y^8 | 8.4706E+00 | 1.0453E+01 |
| x^6 y^10 | 6.7754E+00 | 8.3622E+00 |
| x^4 y^12 | 3.3872E+00 | 4.1808E+00 |
| x^2 y^14 | 9.6769E-01 | 1.1945E+00 |
| x^0 y^16 | 1.2102E-01 | 1.4932E-01 |
| x^18 y^0 | -7.3553E-03 | -2.4192E-02 |
| x^16 y^2 | -6.6169E-02 | -2.1774E-01 |
| x^14 y^4 | -2.6475E-01 | -8.7092E-01 |
| x^12 y^6 | -6.1791E-01 | -2.0321E+00 |
| x^10 y^8 | -9.2642E-01 | -3.0482E+00 |
| x^8 y^10 | -9.2631E-01 | -3.0483E+00 |
| x^6 y^12 | -6.1771E-01 | -2.0322E+00 |
| x^4 y^14 | -2.6515E-01 | -8.7103E-01 |
| x^2 y^16 | -6.6285E-02 | -2.1773E-01 |
| x^0 y^18 | -7.3402E-03 | -2.4202E-02 |
| x^20 y^0 | -5.3883E-04 | 1.6596E-03 |
| x^18 y^2 | -5.3939E-03 | 1.6602E-02 |
| x^16 y^4 | -2.4324E-02 | 7.4693E-02 |
| x^14 y^6 | -6.4448E-02 | 1.9912E-01 |
| x^12 y^8 | -1.1382E-01 | 3.4854E-01 |
| x^10 y^10 | -1.3602E-01 | 4.1822E-01 |
| x^8 y^12 | -1.1345E-01 | 3.4854E-01 |
| x^6 y^14 | -6.4386E-02 | 1.9928E-01 |
| x^4 y^16 | -2.3854E-02 | 7.4789E-02 |
| x^2 y^18 | -5.2374E-03 | 1.6626E-02 |
| x^0 y^20 | -5.5415E-04 | 1.6631E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.681 | mm | 0.0294 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 11.095 | mm | 0.0888 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.187 | mm | 0.0335 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.098 | mm | 0.0248 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.054 | mm | 0.0404 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -4.888 | mm | 0.0391 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.488 | mm | 0.0119 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.207 | mm | 0.0177 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.19) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.48, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.201 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.201.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.067 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 11.2), `f_element5` (calculated -5.103): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
