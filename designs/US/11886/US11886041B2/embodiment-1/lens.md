# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US11886041B2/embodiment-1
- source: US11886041B2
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

A wide-angle lens by CHANGZHOU RAYTECH OPTRONICS CO., LTD., from the patent "Camera optical lens".
It has 8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The
focal length is 1.8 mm at f/1.8, with a half field of 59.995 degrees toward the corner of the image.
The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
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
- Stop: surface 5.
- Entrance pupil diameter 1.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.245), (53.595, 0), (54.177, 46.0963).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.361 | 0.582 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 20.491 | 0.804 | air | R2 in the patent |
| 3 | even asphere | 2.05 | 0.3 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 2.836 | 0.416 | air | R4 in the patent |
| 5 | sphere | infinity | -0.092 | air | S1 in the patent, stop |
| 6 | even asphere | 2.511 | 0.493 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -31.516 | 0.101 | air | R6 in the patent |
| 8 | even asphere | 22.63 | 0.495 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.788 | 0.084 | air | R8 in the patent |
| 10 | even asphere | -13.819 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 4.898 | 0.158 | air | R10 in the patent |
| 12 | even asphere | -3.283 | 0.567 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 12.184 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 3.276 | 0.457 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.03 | 0.04 | air | R14 in the patent |
| 16 | XY polynomial | 1.702 | 0.426 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | XY polynomial | 0.674 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.228 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20.585 | 7.7936E-02 | -3.7492E-02 | 1.4878E-02 | -4.3798E-03 | 9.2012E-04 | -1.3250E-04 | 1.2373E-05 |
| 2 | -10 | 2.8251E-01 | -2.9433E-01 | 4.3308E-01 | -5.3660E-01 | 4.9089E-01 | -3.0458E-01 | 1.2011E-01 |
| 3 | -0.60277 | 6.2323E-02 | 2.1342E-01 | -1.1981E+00 | 4.3452E+00 | -8.9042E+00 | 1.0556E+01 | -6.6900E+00 |
| 4 | 8.743 | 1.0698E-01 | -1.4843E-01 | 1.1009E+00 | -2.8141E+00 | 3.8530E+00 | -1.6640E+00 | -8.0299E-01 |
| 6 | -1.2413 | 4.1284E-02 | 3.8717E-02 | -8.6690E-02 | 2.1106E-01 | -2.0051E-01 | 0 | 0 |
| 7 | 10 | -1.4361E-01 | -1.1074E-01 | 2.5245E-01 | -4.8479E-01 | 1.2382E+00 | -9.6046E-01 | 0 |
| 8 | 3.631 | -1.1530E-01 | -2.4999E-01 | 3.9446E-01 | -7.4218E-01 | 1.3740E+00 | -7.5507E-01 | 0 |
| 9 | 0.94156 | -3.8155E-02 | -3.3493E-01 | 8.0380E-01 | -1.4437E+00 | 2.0216E+00 | -1.8471E+00 | 8.3857E-01 |
| 10 | 10 | -3.1016E-01 | -1.6918E-01 | -8.1254E-02 | 1.1521E+00 | -1.7782E+00 | 8.4740E-01 | 0 |
| 11 | -9.3703 | -1.7911E-01 | -1.2067E-02 | 6.6392E-02 | -1.3669E-02 | 9.3595E-02 | -1.0666E-01 | 3.0841E-02 |
| 12 | -7.6778 | -7.2985E-02 | 1.4276E-01 | -7.2076E-02 | -5.9935E-01 | 1.4937E+00 | -1.4095E+00 | 6.0995E-01 |
| 13 | -10 | -7.4965E-02 | -1.5338E+00 | 3.2791E+00 | -3.2720E+00 | 1.3901E+00 | 3.7657E-01 | -7.2790E-01 |
| 14 | 1.4871 | 3.8179E-01 | -1.2326E+00 | 2.2083E+00 | -2.5199E+00 | 1.6873E+00 | -6.1360E-01 | 8.8166E-02 |
| 15 | -0.69291 | 9.2928E-01 | -6.2584E-01 | 3.6093E-01 | -4.5988E-01 | 4.8219E-01 | -2.8631E-01 | 9.5182E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -6.7412E-07 | 1.6317E-08 |
| 2 | -2.6925E-02 | 2.5849E-03 |
| 3 | 1.7047E+00 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | -1.0194E-01 | 0 |
| 13 | 3.2164E-01 | -5.0090E-02 |
| 14 | 7.6920E-03 | -2.6558E-03 |
| 15 | -1.6669E-02 | 1.2024E-03 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -1.4026 | -3.5609 |
| x^4 y^0 | -1.2791E-01 | -1.9709E-01 |
| x^2 y^2 | -2.5721E-01 | -3.9464E-01 |
| x^0 y^4 | -1.2879E-01 | -1.9793E-01 |
| x^6 y^0 | -6.2240E-01 | 1.0549E-01 |
| x^4 y^2 | -1.8678E+00 | 3.1636E-01 |
| x^2 y^4 | -1.8640E+00 | 3.1718E-01 |
| x^0 y^6 | -6.2153E-01 | 1.0669E-01 |
| x^8 y^0 | 1.2142E+00 | -1.8640E-02 |
| x^6 y^2 | 4.8598E+00 | -7.4269E-02 |
| x^4 y^4 | 7.2880E+00 | -1.1114E-01 |
| x^2 y^6 | 4.8547E+00 | -7.4453E-02 |
| x^0 y^8 | 1.2142E+00 | -1.9520E-02 |
| x^10 y^0 | -1.1099E+00 | -1.5604E-02 |
| x^8 y^2 | -5.5501E+00 | -7.8020E-02 |
| x^6 y^4 | -1.1100E+01 | -1.5585E-01 |
| x^4 y^6 | -1.1101E+01 | -1.5675E-01 |
| x^2 y^8 | -5.5484E+00 | -7.8179E-02 |
| x^0 y^10 | -1.1104E+00 | -1.5381E-02 |
| x^12 y^0 | 5.8128E-01 | 1.2175E-02 |
| x^10 y^2 | 3.4873E+00 | 7.3022E-02 |
| x^8 y^4 | 8.7184E+00 | 1.8248E-01 |
| x^6 y^6 | 1.1625E+01 | 2.4348E-01 |
| x^4 y^8 | 8.7189E+00 | 1.8260E-01 |
| x^2 y^10 | 3.4882E+00 | 7.3152E-02 |
| x^0 y^12 | 5.8158E-01 | 1.2190E-02 |
| x^14 y^0 | -1.8072E-01 | -3.9267E-03 |
| x^12 y^2 | -1.2651E+00 | -2.7484E-02 |
| x^10 y^4 | -3.7952E+00 | -8.2475E-02 |
| x^8 y^6 | -6.3255E+00 | -1.3743E-01 |
| x^6 y^8 | -6.3251E+00 | -1.3739E-01 |
| x^4 y^10 | -3.7951E+00 | -8.2406E-02 |
| x^2 y^12 | -1.2654E+00 | -2.7473E-02 |
| x^0 y^14 | -1.8072E-01 | -3.9266E-03 |
| x^16 y^0 | 3.2351E-02 | 6.8216E-04 |
| x^14 y^2 | 2.5891E-01 | 5.4583E-03 |
| x^12 y^4 | 9.0613E-01 | 1.9106E-02 |
| x^10 y^6 | 1.8121E+00 | 3.8223E-02 |
| x^8 y^8 | 2.2655E+00 | 4.7737E-02 |
| x^6 y^10 | 1.8121E+00 | 3.8230E-02 |
| x^4 y^12 | 9.0607E-01 | 1.9096E-02 |
| x^2 y^14 | 2.5863E-01 | 5.4441E-03 |
| x^0 y^16 | 3.2373E-02 | 6.7549E-04 |
| x^18 y^0 | -2.9877E-03 | -6.2623E-05 |
| x^16 y^2 | -2.6849E-02 | -5.6349E-04 |
| x^14 y^4 | -1.0741E-01 | -2.2531E-03 |
| x^12 y^6 | -2.5058E-01 | -5.2546E-03 |
| x^10 y^8 | -3.7593E-01 | -7.8920E-03 |
| x^8 y^10 | -3.7589E-01 | -7.8916E-03 |
| x^6 y^12 | -2.5092E-01 | -5.2567E-03 |
| x^4 y^14 | -1.0736E-01 | -2.2636E-03 |
| x^2 y^16 | -2.6902E-02 | -5.6779E-04 |
| x^0 y^18 | -3.0292E-03 | -6.1331E-05 |
| x^20 y^0 | 1.0424E-04 | 2.3943E-06 |
| x^18 y^2 | 1.0261E-03 | 2.3900E-05 |
| x^16 y^4 | 4.6045E-03 | 1.0745E-04 |
| x^14 y^6 | 1.2374E-02 | 2.8579E-04 |
| x^12 y^8 | 2.1484E-02 | 5.0181E-04 |
| x^10 y^10 | 2.5793E-02 | 6.0376E-04 |
| x^8 y^12 | 2.1722E-02 | 5.0004E-04 |
| x^6 y^14 | 1.2374E-02 | 2.8779E-04 |
| x^4 y^16 | 4.5356E-03 | 1.0826E-04 |
| x^2 y^18 | 1.1212E-03 | 2.6236E-05 |
| x^0 y^20 | 1.1302E-04 | 2.3321E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.842 | mm | 0.0307 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 9.624 | mm | 0.077 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.28 | mm | 0.0342 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.056 | mm | 0.0244 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.239 | mm | 0.0419 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -4.675 | mm | 0.0374 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.49 | mm | 0.0119 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.18 | mm | 0.0174 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.245) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.595, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.177, 46.0963) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.149 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.149.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.092 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 9.715), `f_element5` (calculated -5.291): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
