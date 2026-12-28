# Wide-angle lens with freeform surfaces, 8 elements, 2.084 mm, f/2

- lens: US12055790B2/embodiment-3
- source: US12055790B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.084
- f_number: 2
- half_field_deg: 60.95
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD., from the patent "Camera optical lens". It has
8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal
length is 2.084 mm at f/2, with a half field of 60.95 degrees toward the corner of the image. The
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
- Entrance pupil diameter 1.042.
- Fields, field angle in deg as (x, y): (0, 0), (0, 39.235), (49.145, 0), (55.2272, 47.208).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -11.86 | 0.339 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | XY polynomial | 2.221 | 0.457 | air | R2 in the patent |
| 3 | sphere | infinity | -0.098 | air | S1 in the patent, stop |
| 4 | even asphere | 2.415 | 0.174 | 1.5444 / 55.82 | R3 in the patent, element 2 |
| 5 | even asphere | 2.035 | 0.05 | air | R4 in the patent |
| 6 | even asphere | 2.103 | 0.251 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -2.813 | 0.059 | air | R6 in the patent |
| 8 | even asphere | -3.433 | 0.342 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | -2.19 | 0.052 | air | R8 in the patent |
| 10 | even asphere | 3.394 | 0.222 | 1.6613 / 20.37 | R9 in the patent, element 5 |
| 11 | even asphere | 2.062 | 0.164 | air | R10 in the patent |
| 12 | even asphere | 7.365 | 0.569 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | even asphere | -3.161 | 0.186 | air | R12 in the patent |
| 14 | even asphere | -1.529 | 0.698 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | -0.882 | 0.032 | air | R14 in the patent |
| 16 | even asphere | 1.731 | 0.541 | 1.6449 / 22.54 | R15 in the patent, element 8 |
| 17 | even asphere | 0.786 | 0.454 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.481 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 4.8536 | 2.1318E-01 | -8.8093E-01 | 4.3789E+00 | -1.4277E+01 | 3.0087E+01 | -2.9830E+01 | -1.2283E+00 |
| 5 | -0.7897 | -1.5850E-02 | -1.8617E-02 | 1.1758E-02 | 9.0267E-02 | 1.9048E-01 | 2.7222E-01 | 2.1100E-02 |
| 6 | -0.97458 | -1.2065E-02 | -8.8603E-03 | -8.8167E-04 | 1.8790E-02 | 1.9619E-02 | 3.4994E-02 | 1.0777E-01 |
| 7 | -36.191 | 6.3550E-02 | 2.8648E-01 | -2.7130E-01 | -3.1962E-01 | 6.2446E-01 | 1.8286E+00 | -2.8068E+00 |
| 8 | -43.046 | 1.8157E-01 | -5.6187E-02 | -3.5756E-01 | 1.3171E-01 | 4.0040E-01 | -2.5795E-01 | -1.3540E+00 |
| 9 | 0.27931 | -1.3686E-01 | 5.7723E-01 | -2.8337E+00 | 5.4828E+00 | -5.7820E+00 | 1.8607E+00 | 4.3538E-01 |
| 10 | -17.343 | -5.1714E-01 | 1.3167E+00 | -4.4116E+00 | 8.0592E+00 | -1.0371E+01 | 7.3375E+00 | -1.6850E+00 |
| 11 | -0.56006 | -4.8662E-01 | 1.0022E+00 | -2.2670E+00 | 3.0261E+00 | -2.5045E+00 | 1.1648E+00 | -2.0065E-01 |
| 12 | -34.772 | -1.7949E-01 | 3.9377E-01 | -7.4151E-01 | 1.0195E+00 | -9.3349E-01 | 4.9522E-01 | -1.0265E-01 |
| 13 | 3.4854 | 4.9817E-02 | -6.5218E-01 | 2.6287E+00 | -6.4985E+00 | 9.2368E+00 | -7.8860E+00 | 4.0865E+00 |
| 14 | 0.037213 | 3.8121E-01 | -6.6118E-01 | 1.6298E+00 | -2.9402E+00 | 2.9004E+00 | -1.5474E+00 | 4.1460E-01 |
| 15 | -2.411 | 2.5140E-02 | 6.2480E-02 | -2.8827E-01 | 7.2900E-01 | -9.1828E-01 | 5.8931E-01 | -1.8594E-01 |
| 16 | -12.194 | -6.6051E-02 | -3.6110E-01 | 7.8307E-01 | -1.1791E+00 | 1.2203E+00 | -8.4070E-01 | 3.5526E-01 |
| 17 | -4.3147 | -1.4632E-01 | 9.1534E-02 | -4.8031E-02 | 1.9296E-02 | -5.9531E-03 | 1.3280E-03 | -1.9556E-04 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -9.0233E+00 | 4.6715E+01 |
| 5 | -9.7007E-01 | -3.2478E+00 |
| 6 | -1.5163E-01 | -2.1855E+00 |
| 7 | 2.1715E+00 | -9.8240E+00 |
| 8 | 2.6435E+00 | -3.6558E+00 |
| 9 | -3.7281E-01 | 2.6832E+00 |
| 10 | 4.8110E-01 | 4.9017E-01 |
| 11 | 1.1934E-02 | 3.1157E-03 |
| 12 | 1.0110E-03 | -2.9769E-03 |
| 13 | -1.1954E+00 | 1.5392E-01 |
| 14 | -4.0067E-02 | -1.9349E-04 |
| 15 | 2.2673E-02 | 1.6715E-04 |
| 16 | -8.1315E-02 | 7.6625E-03 |
| 17 | 1.6716E-05 | -6.1864E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -746.07 | -2.6144 |
| x^4 y^0 | 2.9550E-01 | 6.5220E-01 |
| x^2 y^2 | 5.9073E-01 | 1.3025E+00 |
| x^0 y^4 | 2.9545E-01 | 6.5193E-01 |
| x^6 y^0 | -3.8163E-01 | -3.5676E-01 |
| x^4 y^2 | -1.1447E+00 | -1.0762E+00 |
| x^2 y^4 | -1.1445E+00 | -1.0719E+00 |
| x^0 y^6 | -3.8162E-01 | -3.5691E-01 |
| x^8 y^0 | 3.1238E-01 | -2.3452E+00 |
| x^6 y^2 | 1.2497E+00 | -9.3791E+00 |
| x^4 y^4 | 1.8743E+00 | -1.4067E+01 |
| x^2 y^6 | 1.2500E+00 | -9.3782E+00 |
| x^0 y^8 | 3.1243E-01 | -2.3449E+00 |
| x^10 y^0 | -2.0895E-01 | 1.9901E+01 |
| x^8 y^2 | -1.0447E+00 | 9.9511E+01 |
| x^6 y^4 | -2.0899E+00 | 1.9905E+02 |
| x^4 y^6 | -2.0893E+00 | 1.9903E+02 |
| x^2 y^8 | -1.0446E+00 | 9.9505E+01 |
| x^0 y^10 | -2.0890E-01 | 1.9901E+01 |
| x^12 y^0 | 8.4095E-02 | -7.1184E+01 |
| x^10 y^2 | 5.0459E-01 | -4.2712E+02 |
| x^8 y^4 | 1.2610E+00 | -1.0677E+03 |
| x^6 y^6 | 1.6816E+00 | -1.4236E+03 |
| x^4 y^8 | 1.2615E+00 | -1.0677E+03 |
| x^2 y^10 | 5.0475E-01 | -4.2713E+02 |
| x^0 y^12 | 8.4133E-02 | -7.1184E+01 |
| x^14 y^0 | -1.9716E-02 | 1.2640E+02 |
| x^12 y^2 | -1.3805E-01 | 8.8475E+02 |
| x^10 y^4 | -4.1476E-01 | 2.6547E+03 |
| x^8 y^6 | -6.9298E-01 | 4.4239E+03 |
| x^6 y^8 | -6.9058E-01 | 4.4237E+03 |
| x^4 y^10 | -4.1409E-01 | 2.6547E+03 |
| x^2 y^12 | -1.3831E-01 | 8.8471E+02 |
| x^0 y^14 | -1.9725E-02 | 1.2640E+02 |
| x^16 y^0 | 9.3490E-03 | -9.7023E+01 |
| x^14 y^2 | 7.4701E-02 | -7.7631E+02 |
| x^12 y^4 | 2.6093E-01 | -2.7162E+03 |
| x^10 y^6 | 5.2215E-01 | -5.4335E+03 |
| x^8 y^8 | 6.5111E-01 | -6.7928E+03 |
| x^6 y^10 | 5.2313E-01 | -5.4344E+03 |
| x^4 y^12 | 2.6184E-01 | -2.7165E+03 |
| x^2 y^14 | 7.4502E-02 | -7.7625E+02 |
| x^0 y^16 | 9.3089E-03 | -9.7018E+01 |
| x^18 y^0 | -4.4323E-03 | -5.4054E+00 |
| x^16 y^2 | -3.9948E-02 | -4.8656E+01 |
| x^14 y^4 | -1.6009E-01 | -1.9372E+02 |
| x^12 y^6 | -3.7396E-01 | -4.5470E+02 |
| x^10 y^8 | -5.5575E-01 | -6.8392E+02 |
| x^8 y^10 | -5.6096E-01 | -6.7692E+02 |
| x^6 y^12 | -3.7202E-01 | -4.5279E+02 |
| x^4 y^14 | -1.5999E-01 | -1.9449E+02 |
| x^2 y^16 | -4.0399E-02 | -4.8402E+01 |
| x^0 y^18 | -4.4692E-03 | -5.3978E+00 |
| x^20 y^0 | 6.5401E-04 | 3.5257E+01 |
| x^18 y^2 | 6.4589E-03 | 3.5282E+02 |
| x^16 y^4 | 2.9868E-02 | 1.5881E+03 |
| x^14 y^6 | 8.1142E-02 | 4.2202E+03 |
| x^12 y^8 | 1.3373E-01 | 7.3888E+03 |
| x^10 y^10 | 1.6029E-01 | 8.8678E+03 |
| x^8 y^12 | 1.3770E-01 | 7.3928E+03 |
| x^6 y^14 | 8.2920E-02 | 4.2339E+03 |
| x^4 y^16 | 2.8982E-02 | 1.5853E+03 |
| x^2 y^18 | 4.8680E-03 | 3.5372E+02 |
| x^0 y^20 | 5.4941E-04 | 3.5274E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.084 | mm | 0.00834 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.393 | mm | 0.0271 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -28.259 | mm | 0.226 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.241 | mm | 0.0179 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 10.081 | mm | 0.0806 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.413 | mm | 0.0673 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 4.124 | mm | 0.033 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 2.758 | mm | 0.0221 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.854 | mm | 0.0228 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 39.235) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (49.145, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (55.2272, 47.208) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.183 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.183.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent's text labels some columns of the XY table with wrong powers (x^8 y^6 where x^8 y^4
  belongs). The columns follow the regular order of the powers, so the terms were taken in that
  order.
- The stop lies 0.098 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element5` (calculated -8.51), `f_element8` (calculated -2.879): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
