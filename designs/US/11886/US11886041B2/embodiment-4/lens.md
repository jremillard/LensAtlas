# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US11886041B2/embodiment-4
- source: US11886041B2
- example: Embodiment 4, tables 10, 11, 12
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.54), (53.195, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.113 | 0.584 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | -83.333 | 0.686 | air | R2 in the patent |
| 3 | even asphere | 2.993 | 0.361 | 1.6501 / 21.44 | R3 in the patent, element 2 |
| 4 | even asphere | 4.744 | 0.474 | air | R4 in the patent |
| 5 | sphere | infinity | -0.063 | air | S1 in the patent, stop |
| 6 | even asphere | 3.869 | 0.25 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | 2.552 | 0.041 | air | R6 in the patent |
| 8 | even asphere | 1.776 | 0.769 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -2.185 | 0.23 | air | R8 in the patent |
| 10 | even asphere | -7.795 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 5.907 | 0.115 | air | R10 in the patent |
| 12 | even asphere | -11.611 | 0.57 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 31.717 | 0.073 | air | R12 in the patent |
| 14 | even asphere | 6.447 | 0.538 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.016 | 0.048 | air | R14 in the patent |
| 16 | XY polynomial | 1.304 | 0.373 | 1.5661 / 37.7 | R15 in the patent, element 8 |
| 17 | XY polynomial | 0.6 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.215 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.296 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -16.448 | 8.9150E-02 | -4.4541E-02 | 1.8039E-02 | -5.4163E-03 | 1.1446E-03 | -1.6303E-04 | 1.4843E-05 |
| 2 | -50 | 3.2068E-01 | -3.3229E-01 | 5.2647E-01 | -7.0077E-01 | 6.7702E-01 | -4.3385E-01 | 1.7178E-01 |
| 3 | 4.0088 | 1.0515E-01 | -6.7827E-02 | 4.3391E-01 | -1.3413E+00 | 2.9845E+00 | -4.3177E+00 | 3.7897E+00 |
| 4 | 1.1827 | 1.8623E-01 | 8.9191E-02 | -1.0402E-01 | 1.1798E+00 | -3.0915E+00 | 3.9262E+00 | -1.8818E+00 |
| 6 | 2.143 | 7.8963E-02 | 1.6583E-01 | -9.0579E-01 | 2.9694E+00 | -5.5460E+00 | 5.3440E+00 | -2.0995E+00 |
| 7 | 3.4299 | -2.5666E-01 | 7.0948E-01 | -1.9602E+00 | 3.8495E+00 | -4.9114E+00 | 3.5982E+00 | -1.2197E+00 |
| 8 | 0.4508 | -2.6206E-01 | 5.7599E-01 | -1.3434E+00 | 2.0212E+00 | -1.5694E+00 | -1.1536E-01 | 1.1327E+00 |
| 9 | 0.16976 | -1.1717E-01 | -4.8621E-03 | 4.0862E-01 | -1.1261E+00 | 1.5820E+00 | -1.2077E+00 | 4.1137E-01 |
| 10 | 47.485 | -4.0687E-01 | 1.5731E-01 | 4.0411E-01 | -6.5239E-01 | 2.0526E-01 | 2.9870E-01 | -2.9216E-01 |
| 11 | 9.151 | -2.0353E-01 | -1.2007E-01 | 9.2482E-01 | -1.5693E+00 | 1.4314E+00 | -7.5061E-01 | 2.1213E-01 |
| 12 | 48.682 | 9.8439E-02 | -4.4812E-01 | 9.5741E-01 | -1.1367E+00 | 7.6471E-01 | -2.8331E-01 | 5.3830E-02 |
| 13 | 49.825 | -1.3832E-02 | -3.6185E-01 | 2.1162E-01 | 1.6804E-01 | -2.7502E-01 | 1.4461E-01 | -3.4070E-02 |
| 14 | -8.5533 | 2.0466E-01 | -4.7174E-01 | 6.2035E-01 | -5.7928E-01 | 3.8054E-01 | -1.9414E-01 | 7.1958E-02 |
| 15 | -0.70275 | 5.2597E-01 | -7.0473E-01 | 1.3767E+00 | -1.6951E+00 | 1.2336E+00 | -5.5551E-01 | 1.5356E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.8076E-07 | 1.8082E-08 |
| 2 | -3.7551E-02 | 3.4208E-03 |
| 3 | -1.8111E+00 | 3.5375E-01 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -5.7662E-01 | 0 |
| 9 | 0 | 0 |
| 10 | 8.0008E-02 | 0 |
| 11 | -2.5326E-02 | 0 |
| 12 | -4.3638E-03 | 0 |
| 13 | 3.0130E-03 | 0 |
| 14 | -1.5887E-02 | 1.5038E-03 |
| 15 | -2.3850E-02 | 1.5894E-03 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -1.3162 | -3.0174 |
| x^4 y^0 | -4.5639E-01 | -2.2015E-01 |
| x^2 y^2 | -9.1337E-01 | -4.4053E-01 |
| x^0 y^4 | -4.5596E-01 | -2.1981E-01 |
| x^6 y^0 | 2.2973E-01 | 1.6893E-01 |
| x^4 y^2 | 6.9048E-01 | 5.0778E-01 |
| x^2 y^4 | 6.8926E-01 | 5.0645E-01 |
| x^0 y^6 | 2.2926E-01 | 1.6893E-01 |
| x^8 y^0 | -2.0632E-02 | -8.9928E-02 |
| x^6 y^2 | -8.2961E-02 | -3.6027E-01 |
| x^4 y^4 | -1.2443E-01 | -5.3992E-01 |
| x^2 y^6 | -8.2306E-02 | -3.5967E-01 |
| x^0 y^8 | -2.0510E-02 | -9.0086E-02 |
| x^10 y^0 | -4.8159E-02 | 3.2614E-02 |
| x^8 y^2 | -2.4085E-01 | 1.6314E-01 |
| x^6 y^4 | -4.8147E-01 | 3.2639E-01 |
| x^4 y^6 | -4.8167E-01 | 3.2607E-01 |
| x^2 y^8 | -2.4091E-01 | 1.6316E-01 |
| x^0 y^10 | -4.8136E-02 | 3.2672E-02 |
| x^12 y^0 | 3.1437E-02 | -7.9164E-03 |
| x^10 y^2 | 1.8863E-01 | -4.7482E-02 |
| x^8 y^4 | 4.7157E-01 | -1.1876E-01 |
| x^6 y^6 | 6.2883E-01 | -1.5828E-01 |
| x^4 y^8 | 4.7146E-01 | -1.1872E-01 |
| x^2 y^10 | 1.8865E-01 | -4.7532E-02 |
| x^0 y^12 | 3.1433E-02 | -7.9125E-03 |
| x^14 y^0 | -9.4195E-03 | 1.2487E-03 |
| x^12 y^2 | -6.5931E-02 | 8.7403E-03 |
| x^10 y^4 | -1.9781E-01 | 2.6222E-02 |
| x^8 y^6 | -3.2966E-01 | 4.3690E-02 |
| x^6 y^8 | -3.2970E-01 | 4.3703E-02 |
| x^4 y^10 | -1.9778E-01 | 2.6227E-02 |
| x^2 y^12 | -6.5946E-02 | 8.7332E-03 |
| x^0 y^14 | -9.4125E-03 | 1.2459E-03 |
| x^16 y^0 | 1.5506E-03 | -1.2194E-04 |
| x^14 y^2 | 1.2407E-02 | -9.7632E-04 |
| x^12 y^4 | 4.3420E-02 | -3.4159E-03 |
| x^10 y^6 | 8.6848E-02 | -6.8291E-03 |
| x^8 y^8 | 1.0854E-01 | -8.5393E-03 |
| x^6 y^10 | 8.6857E-02 | -6.8297E-03 |
| x^4 y^12 | 4.3443E-02 | -3.4184E-03 |
| x^2 y^14 | 1.2388E-02 | -9.7295E-04 |
| x^0 y^16 | 1.5384E-03 | -1.2232E-04 |
| x^18 y^0 | -1.3595E-04 | 6.6862E-06 |
| x^16 y^2 | -1.2237E-03 | 6.0108E-05 |
| x^14 y^4 | -4.8964E-03 | 2.4038E-04 |
| x^12 y^6 | -1.1421E-02 | 5.6130E-04 |
| x^10 y^8 | -1.7143E-02 | 8.4131E-04 |
| x^8 y^10 | -1.7136E-02 | 8.4076E-04 |
| x^6 y^12 | -1.1407E-02 | 5.6162E-04 |
| x^4 y^14 | -4.8998E-03 | 2.4013E-04 |
| x^2 y^16 | -1.2180E-03 | 6.1588E-05 |
| x^0 y^18 | -1.3262E-04 | 6.6849E-06 |
| x^20 y^0 | 4.9903E-06 | -1.5861E-07 |
| x^18 y^2 | 4.9836E-05 | -1.5577E-06 |
| x^16 y^4 | 2.2448E-04 | -7.0295E-06 |
| x^14 y^6 | 6.0062E-04 | -1.8763E-05 |
| x^12 y^8 | 1.0469E-03 | -3.2949E-05 |
| x^10 y^10 | 1.2562E-03 | -3.9426E-05 |
| x^8 y^12 | 1.0521E-03 | -3.2670E-05 |
| x^6 y^14 | 6.0275E-04 | -1.8599E-05 |
| x^4 y^16 | 2.1006E-04 | -7.3646E-06 |
| x^2 y^18 | 5.5304E-05 | -1.7880E-06 |
| x^0 y^20 | 4.7273E-06 | -1.4229E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.98 | mm | 0.0318 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 11.433 | mm | 0.0915 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -14.706 | mm | 0.118 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 1.926 | mm | 0.0154 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -4.86 | mm | 0.0389 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -15.49 | mm | 0.124 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.649 | mm | 0.0132 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.421 | mm | 0.0194 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.54) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.195, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.4 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.4.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.063 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 11.54), `f_element5` (calculated -4.907): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- **Doubtful value** `ih_d`: printed 3, calculated 3.103. No misprint was found that explains it.
- A second AI compared the numbers with the source and found no mistake.
