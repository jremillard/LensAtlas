# Miniature camera lens with freeform surfaces, 5 elements, 5.739 mm, f/2.4

- lens: US11693210B2/embodiment-2
- source: US11693210B2
- example: Embodiment 2, tables 4, 5, 6
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.739
- f_number: 2.4
- half_field_deg: 22.95
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 5.739 mm at f/2.4, with a half field of 22.95 degrees toward the corner of the
image. The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.391.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.495), (18.875, 0), (18.7141, 14.2554).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.423 | air | S1 in the patent, stop |
| 2 | even asphere | 1.794 | 0.912 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 3 | even asphere | -11.805 | 0.346 | air | R2 in the patent |
| 4 | even asphere | -5.905 | 0.235 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 3.143 | 0.501 | air | R4 in the patent |
| 6 | even asphere | 6.671 | 0.485 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -13.562 | 0.819 | air | R6 in the patent |
| 8 | XY polynomial | 6.078 | 0.37 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | XY polynomial | 3.699 | 0.794 | air | R8 in the patent |
| 10 | even asphere | -3.59 | 0.577 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -18.206 | 0.236 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.204 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.011158 | -1.6266E-03 | 2.7878E-03 | -4.7582E-03 | 4.9463E-03 | -1.3136E-03 | -7.4725E-04 | 2.6391E-04 |
| 3 | 87.201 | 3.6569E-02 | -6.8508E-03 | 9.4211E-03 | -3.3451E-03 | -1.9381E-03 | -8.4638E-04 | 1.5731E-03 |
| 4 | 23.09 | 7.5790E-02 | 8.3125E-03 | -2.5941E-02 | -2.8975E-03 | 1.0370E-02 | 2.4834E-03 | -1.4538E-03 |
| 5 | 3.8669 | 8.1981E-03 | 7.5612E-02 | -6.3518E-02 | -4.8011E-03 | 2.2987E-02 | 7.1899E-03 | -5.0743E-03 |
| 6 | -114.91 | -3.8500E-02 | 2.7078E-02 | 7.6933E-03 | 3.7703E-03 | -5.3119E-03 | -2.0512E-03 | 2.1779E-03 |
| 7 | 77.782 | -8.1537E-02 | 5.4943E-02 | -1.4212E-02 | 3.6900E-03 | 2.7167E-03 | -2.2876E-03 | 9.8737E-04 |
| 10 | 0.6511 | -6.5786E-03 | 7.6819E-03 | -1.5490E-03 | -1.7804E-04 | 6.8629E-05 | 2.1369E-05 | -3.8152E-06 |
| 11 | -786.63 | -5.4007E-02 | 1.3401E-02 | -2.6503E-03 | 1.2281E-04 | 8.2461E-06 | -2.7661E-06 | 6.1371E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.0610E-04 | -9.2752E-05 |
| 3 | 9.2705E-04 | -6.5300E-04 |
| 4 | 4.8643E-04 | -7.5337E-04 |
| 5 | -1.6547E-03 | -9.9430E-04 |
| 6 | 1.0432E-03 | -8.7590E-04 |
| 7 | -2.7955E-04 | -9.1060E-05 |
| 10 | 5.1014E-07 | -1.5489E-07 |
| 11 | -6.6791E-10 | 2.7121E-09 |

| term | surface 8 | surface 9 |
|---|---|---|
| K | 14.934 | 2.3609 |
| x^4 y^0 | -1.8130E-01 | -1.2323E-01 |
| x^2 y^2 | -3.6627E-01 | -2.5073E-01 |
| x^0 y^4 | -1.8158E-01 | -1.2315E-01 |
| x^6 y^0 | 1.9849E-02 | 2.4082E-02 |
| x^4 y^2 | 6.0904E-02 | 7.6214E-02 |
| x^2 y^4 | 6.3908E-02 | 7.8543E-02 |
| x^0 y^6 | 1.9974E-02 | 2.4372E-02 |
| x^8 y^0 | 6.3145E-03 | 3.0552E-03 |
| x^6 y^2 | 2.4653E-02 | 8.0226E-03 |
| x^4 y^4 | 3.7989E-02 | 1.0468E-02 |
| x^2 y^6 | 2.6314E-02 | 8.6237E-03 |
| x^0 y^8 | 6.7645E-03 | 2.0121E-03 |
| x^10 y^0 | -5.5438E-03 | -1.0458E-03 |
| x^8 y^2 | -2.6806E-02 | -4.0573E-03 |
| x^6 y^4 | -6.1581E-02 | -5.4287E-03 |
| x^4 y^6 | -5.3580E-02 | -7.7112E-03 |
| x^2 y^8 | -2.8150E-02 | -3.2788E-03 |
| x^0 y^10 | -6.4957E-03 | -5.1469E-04 |
| x^12 y^0 | 3.8878E-03 | -8.2674E-04 |
| x^10 y^2 | 2.3220E-02 | -3.3896E-03 |
| x^8 y^4 | 5.6329E-02 | -1.0128E-02 |
| x^6 y^6 | 7.5809E-02 | -1.2586E-02 |
| x^4 y^8 | 5.7453E-02 | -9.7481E-03 |
| x^2 y^10 | 2.3253E-02 | -3.8079E-03 |
| x^0 y^12 | 3.9175E-03 | -4.7022E-04 |
| x^14 y^0 | -1.9024E-03 | 3.9506E-04 |
| x^12 y^2 | -1.3691E-02 | 1.8133E-03 |
| x^10 y^4 | -3.8745E-02 | 4.8710E-03 |
| x^8 y^6 | -6.5398E-02 | 7.7238E-03 |
| x^6 y^8 | -6.7245E-02 | 8.1654E-03 |
| x^4 y^10 | -4.3262E-02 | 4.7759E-03 |
| x^2 y^12 | -1.3131E-02 | 1.6477E-03 |
| x^0 y^14 | -9.0713E-04 | 1.4466E-04 |
| x^16 y^0 | 2.3129E-04 | -7.8961E-05 |
| x^14 y^2 | 1.4357E-03 | -6.0152E-04 |
| x^12 y^4 | 8.2711E-03 | -1.6054E-03 |
| x^10 y^6 | 1.7064E-02 | -3.0457E-03 |
| x^8 y^8 | 1.7743E-02 | -3.8658E-03 |
| x^6 y^10 | 1.2338E-02 | -3.1588E-03 |
| x^4 y^12 | 4.6157E-03 | -1.5625E-03 |
| x^2 y^14 | 3.3641E-03 | -4.5895E-04 |
| x^0 y^16 | -2.1211E-04 | -4.1099E-05 |
| x^18 y^0 | -8.3503E-05 | 2.1566E-05 |
| x^16 y^2 | -8.6117E-04 | 2.0360E-04 |
| x^14 y^4 | -2.2571E-03 | 5.9200E-04 |
| x^12 y^6 | -5.2951E-03 | 2.2067E-03 |
| x^10 y^8 | -6.6903E-03 | 2.6691E-03 |
| x^8 y^10 | -5.5466E-04 | 2.7717E-03 |
| x^6 y^12 | -5.4516E-03 | 1.8396E-03 |
| x^4 y^14 | -1.1642E-02 | 7.5764E-04 |
| x^2 y^16 | 4.6506E-03 | 1.0843E-04 |
| x^0 y^18 | -3.3928E-04 | 3.0287E-05 |
| x^20 y^0 | -8.7421E-06 | -4.7414E-06 |
| x^18 y^2 | 2.4274E-05 | -4.2736E-05 |
| x^16 y^4 | -7.6733E-04 | -5.6187E-05 |
| x^14 y^6 | -5.3817E-03 | -6.0296E-04 |
| x^12 y^8 | -6.4009E-03 | -8.4240E-04 |
| x^10 y^10 | -1.7066E-02 | -1.0331E-03 |
| x^8 y^12 | -1.1177E-03 | -7.4816E-04 |
| x^6 y^14 | 2.8616E-03 | -3.7714E-04 |
| x^4 y^16 | 4.7533E-03 | -1.2013E-04 |
| x^2 y^18 | -5.2575E-03 | -8.5182E-05 |
| x^0 y^20 | 1.8388E-04 | -8.7512E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.739 | mm | 0.023 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 2.917 | mm | 0.0233 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -3.036 | mm | 0.0243 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 6.753 | mm | 0.054 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -18.289 | mm | 0.146 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.294 | mm | 0.0664 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 14.495) deg | 1.5 | mm | 0.03 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (18.875, 0) deg | 2 | mm | 0.04 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (18.7141, 14.2554) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.689 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.689.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.423 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -3.071), `f_element3` (calculated 6.83): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
