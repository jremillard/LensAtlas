# Wide-angle lens with freeform surfaces, 8 elements, 2.1 mm, f/2

- lens: US11947188B2/embodiment-4
- source: US11947188B2
- example: Embodiment 4, tables 10, 11, 12
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2
- half_field_deg: 60.49
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens
including eight lenses of −+++−−+− or −−++−++− refractive powers". It has 8 elements with 2 freeform
surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal length is 2.1 mm at f/2,
with a half field of 60.49 degrees toward the corner of the image. The free form corrects the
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
- Entrance pupil diameter 1.049.
- Fields, field angle in deg as (x, y): (0, 0), (0, 39.045), (48.865, 0), (54.7204, 46.6701).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -11.821 | 0.339 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | XY polynomial | 2.222 | 0.458 | air | R2 in the patent |
| 3 | sphere | infinity | -0.099 | air | S1 in the patent, stop |
| 4 | even asphere | 2.419 | 0.174 | 1.5444 / 55.82 | R3 in the patent, element 2 |
| 5 | even asphere | 2.039 | 0.05 | air | R4 in the patent |
| 6 | even asphere | 2.106 | 0.251 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -2.82 | 0.058 | air | R6 in the patent |
| 8 | even asphere | -3.439 | 0.341 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | -2.196 | 0.054 | air | R8 in the patent |
| 10 | even asphere | 3.403 | 0.222 | 1.6613 / 20.37 | R9 in the patent, element 5 |
| 11 | even asphere | 2.065 | 0.164 | air | R10 in the patent |
| 12 | even asphere | 7.386 | 0.571 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | even asphere | -3.168 | 0.187 | air | R12 in the patent |
| 14 | even asphere | -1.532 | 0.699 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | -0.884 | 0.032 | air | R14 in the patent |
| 16 | even asphere | 1.737 | 0.542 | 1.6449 / 22.54 | R15 in the patent, element 8 |
| 17 | even asphere | 0.788 | 0.455 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.491 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 4.8614 | 2.1198E-01 | -8.7213E-01 | 4.3175E+00 | -1.4023E+01 | 2.9432E+01 | -2.9064E+01 | -1.1819E+00 |
| 5 | -0.79785 | -1.5947E-02 | -1.8394E-02 | 1.1746E-02 | 8.9504E-02 | 1.8770E-01 | 2.6435E-01 | -1.0287E-03 |
| 6 | -0.97466 | -1.2019E-02 | -8.8807E-03 | -1.0618E-03 | 1.7941E-02 | 1.7541E-02 | 3.0572E-02 | 1.0119E-01 |
| 7 | -36.175 | 6.3132E-02 | 2.8356E-01 | -2.6747E-01 | -3.1366E-01 | 6.1160E-01 | 1.7835E+00 | -2.7196E+00 |
| 8 | -43.051 | 1.8050E-01 | -5.5668E-02 | -3.5273E-01 | 1.2920E-01 | 3.9132E-01 | -2.5201E-01 | -1.3153E+00 |
| 9 | 0.28052 | -1.3608E-01 | 5.7150E-01 | -2.7943E+00 | 5.3852E+00 | -5.6562E+00 | 1.8132E+00 | 4.2359E-01 |
| 10 | -17.312 | -5.1403E-01 | 1.3036E+00 | -4.3503E+00 | 7.9155E+00 | -1.0146E+01 | 7.1493E+00 | -1.6355E+00 |
| 11 | -0.55967 | -4.8371E-01 | 9.9225E-01 | -2.2355E+00 | 2.9722E+00 | -2.4500E+00 | 1.1350E+00 | -1.9465E-01 |
| 12 | -34.797 | -1.7843E-01 | 3.8986E-01 | -7.3121E-01 | 1.0013E+00 | -9.1320E-01 | 4.8252E-01 | -9.9603E-02 |
| 13 | 3.4846 | 4.9521E-02 | -6.4570E-01 | 2.5922E+00 | -6.3826E+00 | 9.0360E+00 | -7.6838E+00 | 3.9659E+00 |
| 14 | 0.037284 | 3.7893E-01 | -6.5461E-01 | 1.6072E+00 | -2.8878E+00 | 2.8373E+00 | -1.5078E+00 | 4.0236E-01 |
| 15 | -2.4111 | 2.4931E-02 | 6.1856E-02 | -2.8427E-01 | 7.1601E-01 | -8.9832E-01 | 5.7420E-01 | -1.8045E-01 |
| 16 | -12.196 | -6.5662E-02 | -3.5751E-01 | 7.7219E-01 | -1.1581E+00 | 1.1938E+00 | -8.1914E-01 | 3.4478E-01 |
| 17 | -4.316 | -1.4544E-01 | 9.0603E-02 | -4.7364E-02 | 1.8953E-02 | -5.8237E-03 | 1.2939E-03 | -1.8978E-04 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -8.6883E+00 | 4.5152E+01 |
| 5 | -1.0202E+00 | -3.3512E+00 |
| 6 | -1.5389E-01 | -2.1426E+00 |
| 7 | 2.1107E+00 | -9.4183E+00 |
| 8 | 2.5555E+00 | -3.5139E+00 |
| 9 | -3.6076E-01 | 2.5810E+00 |
| 10 | 4.6492E-01 | 4.7103E-01 |
| 11 | 1.1639E-02 | 2.9932E-03 |
| 12 | 9.9821E-04 | -2.8428E-03 |
| 13 | -1.1555E+00 | 1.4818E-01 |
| 14 | -3.8722E-02 | -1.8001E-04 |
| 15 | 2.1915E-02 | 1.6062E-04 |
| 16 | -7.8600E-02 | 7.3770E-03 |
| 17 | 1.6158E-05 | -5.9559E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -752.13 | -2.6291 |
| x^4 y^0 | 2.9613E-01 | 6.5321E-01 |
| x^2 y^2 | 5.9192E-01 | 1.3056E+00 |
| x^0 y^4 | 2.9606E-01 | 6.5298E-01 |
| x^6 y^0 | -3.8237E-01 | -3.5752E-01 |
| x^4 y^2 | -1.1469E+00 | -1.0781E+00 |
| x^2 y^4 | -1.1467E+00 | -1.0728E+00 |
| x^0 y^6 | -3.8231E-01 | -3.5743E-01 |
| x^8 y^0 | 3.1304E-01 | -2.3504E+00 |
| x^6 y^2 | 1.2527E+00 | -9.3989E+00 |
| x^4 y^4 | 1.8782E+00 | -1.4096E+01 |
| x^2 y^6 | 1.2529E+00 | -9.3968E+00 |
| x^0 y^8 | 3.1310E-01 | -2.3491E+00 |
| x^10 y^0 | -2.0933E-01 | 1.9941E+01 |
| x^8 y^2 | -1.0465E+00 | 9.9701E+01 |
| x^6 y^4 | -2.0936E+00 | 1.9946E+02 |
| x^4 y^6 | -2.0933E+00 | 1.9942E+02 |
| x^2 y^8 | -1.0464E+00 | 9.9700E+01 |
| x^0 y^10 | -2.0901E-01 | 1.9942E+01 |
| x^12 y^0 | 8.4291E-02 | -7.1326E+01 |
| x^10 y^2 | 5.0510E-01 | -4.2803E+02 |
| x^8 y^4 | 1.2638E+00 | -1.0698E+03 |
| x^6 y^6 | 1.6853E+00 | -1.4264E+03 |
| x^4 y^8 | 1.2635E+00 | -1.0698E+03 |
| x^2 y^10 | 5.0574E-01 | -4.2800E+02 |
| x^0 y^12 | 8.4323E-02 | -7.1323E+01 |
| x^14 y^0 | -1.9715E-02 | 1.2666E+02 |
| x^12 y^2 | -1.3846E-01 | 8.8639E+02 |
| x^10 y^4 | -4.1573E-01 | 2.6601E+03 |
| x^8 y^6 | -6.9379E-01 | 4.4329E+03 |
| x^6 y^8 | -6.9062E-01 | 4.4324E+03 |
| x^4 y^10 | -4.1496E-01 | 2.6600E+03 |
| x^2 y^12 | -1.3920E-01 | 8.8641E+02 |
| x^0 y^14 | -1.9802E-02 | 1.2666E+02 |
| x^16 y^0 | 9.3835E-03 | -9.7206E+01 |
| x^14 y^2 | 7.4722E-02 | -7.7798E+02 |
| x^12 y^4 | 2.6174E-01 | -2.7216E+03 |
| x^10 y^6 | 5.2180E-01 | -5.4435E+03 |
| x^8 y^8 | 6.4781E-01 | -6.8050E+03 |
| x^6 y^10 | 5.1887E-01 | -5.4455E+03 |
| x^4 y^12 | 2.6176E-01 | -2.7224E+03 |
| x^2 y^14 | 7.4112E-02 | -7.7810E+02 |
| x^0 y^16 | 9.3094E-03 | -9.7198E+01 |
| x^18 y^0 | -4.4410E-03 | -5.3916E+00 |
| x^16 y^2 | -4.0271E-02 | -4.8434E+01 |
| x^14 y^4 | -1.5996E-01 | -1.9384E+02 |
| x^12 y^6 | -3.7315E-01 | -4.5277E+02 |
| x^10 y^8 | -5.6019E-01 | -6.8072E+02 |
| x^8 y^10 | -5.6019E-01 | -6.8242E+02 |
| x^6 y^12 | -3.7118E-01 | -4.4858E+02 |
| x^4 y^14 | -1.6174E-01 | -1.9379E+02 |
| x^2 y^16 | -4.0790E-02 | -4.8914E+01 |
| x^0 y^18 | -4.3887E-03 | -5.3753E+00 |
| x^20 y^0 | 6.5535E-04 | 3.5373E+01 |
| x^18 y^2 | 6.1673E-03 | 3.5520E+02 |
| x^16 y^4 | 3.0689E-02 | 1.5945E+03 |
| x^14 y^6 | 8.7477E-02 | 4.2444E+03 |
| x^12 y^8 | 1.3088E-01 | 7.4064E+03 |
| x^10 y^10 | 1.6577E-01 | 8.8508E+03 |
| x^8 y^12 | 1.4370E-01 | 7.3931E+03 |
| x^6 y^14 | 8.5758E-02 | 4.2654E+03 |
| x^4 y^16 | 2.7356E-02 | 1.5930E+03 |
| x^2 y^18 | 5.1874E-03 | 3.5378E+02 |
| x^0 y^20 | 5.6242E-04 | 3.5394E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.39 | mm | 0.0271 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -28.27 | mm | 0.226 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.25 | mm | 0.018 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 10.13 | mm | 0.081 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.41 | mm | 0.0673 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 4.13 | mm | 0.033 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 2.77 | mm | 0.0222 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.86 | mm | 0.0229 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 39.045) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (48.865, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.7204, 46.6701) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.199 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.199.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.099 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element5` (calculated -8.504): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.555 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
