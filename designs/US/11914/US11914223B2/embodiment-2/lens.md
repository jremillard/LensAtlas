# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US11914223B2/embodiment-2
- source: US11914223B2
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

A wide-angle lens by Changzhou Raytech Optronics Co., Ltd., from the patent "Camera optical lens".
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.955), (53.7, 0), (54.177, 46.0963).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.017 | 0.582 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | -28.571 | 0.617 | air | R2 in the patent |
| 3 | even asphere | 2.861 | 0.404 | 1.6501 / 21.44 | R3 in the patent, element 2 |
| 4 | even asphere | 4.278 | 0.461 | air | R4 in the patent |
| 5 | sphere | infinity | -0.056 | air | S1 in the patent, stop |
| 6 | even asphere | 4.061 | 0.282 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | 3.383 | 0.04 | air | R6 in the patent |
| 8 | even asphere | 2.274 | 0.784 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.925 | 0.193 | air | R8 in the patent |
| 10 | even asphere | -7.142 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 7.247 | 0.144 | air | R10 in the patent |
| 12 | even asphere | -9.356 | 0.573 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 31.651 | 0.072 | air | R12 in the patent |
| 14 | even asphere | 6.922 | 0.501 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.031 | 0.04 | air | R14 in the patent |
| 16 | XY polynomial | 1.435 | 0.411 | 1.5661 / 37.7 | R15 in the patent, element 8 |
| 17 | XY polynomial | 0.632 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.301 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.706 | 8.7529E-02 | -4.4200E-02 | 1.7825E-02 | -5.3298E-03 | 1.1269E-03 | -1.6157E-04 | 1.4909E-05 |
| 2 | -16.02 | 3.3552E-01 | -3.4594E-01 | 4.9769E-01 | -5.8556E-01 | 4.9704E-01 | -2.7845E-01 | 9.4608E-02 |
| 3 | 4.1107 | 1.2456E-01 | -2.1769E-01 | 1.2383E+00 | -3.9967E+00 | 8.4689E+00 | -1.1342E+01 | 9.2086E+00 |
| 4 | 12.571 | 1.7804E-01 | 1.0777E-01 | -2.5919E-01 | 2.1822E+00 | -5.6723E+00 | 7.3671E+00 | -3.6965E+00 |
| 6 | -2.4194 | 8.4381E-02 | 1.6196E-02 | 2.9581E-02 | -8.5438E-02 | 0 | 0 | 0 |
| 7 | 4.8346 | -1.8301E-01 | 3.7464E-01 | -9.3099E-01 | 1.4753E+00 | -1.1371E+00 | 2.6043E-01 | 0 |
| 8 | 0.7701 | -1.8426E-01 | 2.3530E-01 | -4.0131E-01 | 2.1315E-01 | 1.4511E-01 | -1.1297E-01 | 0 |
| 9 | 0.73797 | -1.3973E-01 | 1.7917E-02 | 3.9920E-01 | -1.2036E+00 | 1.7235E+00 | -1.3283E+00 | 4.6748E-01 |
| 10 | 38.022 | -4.4151E-01 | 2.5245E-01 | 1.5174E-01 | -4.2158E-01 | 3.5434E-01 | -1.1037E-01 | 0 |
| 11 | 11.295 | -2.3391E-01 | 2.7921E-02 | 5.8746E-01 | -1.2689E+00 | 1.4008E+00 | -8.6157E-01 | 2.7776E-01 |
| 12 | 37.715 | 6.5369E-02 | -2.3539E-01 | 3.6996E-01 | -1.0019E-01 | -5.5229E-01 | 8.7662E-01 | -5.8357E-01 |
| 13 | 16.055 | -9.0351E-03 | -1.6432E-01 | -5.8898E-01 | 1.4995E+00 | -1.4621E+00 | 7.4157E-01 | -1.9341E-01 |
| 14 | 8.8453 | 2.1381E-01 | -2.7028E-01 | -4.1922E-02 | 5.2670E-01 | -7.3566E-01 | 5.0164E-01 | -1.8843E-01 |
| 15 | -0.69551 | 5.1317E-01 | -6.9098E-01 | 1.6054E+00 | -2.1433E+00 | 1.6108E+00 | -7.2824E-01 | 1.9827E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.9885E-07 | 1.8889E-08 |
| 2 | -1.7164E-02 | 1.2284E-03 |
| 3 | -4.1124E+00 | 7.6517E-01 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -3.6896E-02 | 0 |
| 12 | 1.8767E-01 | -2.4031E-02 |
| 13 | 2.0525E-02 | 0 |
| 14 | 3.7547E-02 | -3.1076E-03 |
| 15 | -2.9991E-02 | 1.9365E-03 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -1.0004 | -3.0063 |
| x^4 y^0 | -4.2029E-01 | -2.2940E-01 |
| x^2 y^2 | -8.4187E-01 | -4.5999E-01 |
| x^0 y^4 | -4.2023E-01 | -2.2944E-01 |
| x^6 y^0 | 1.1343E-01 | 1.8729E-01 |
| x^4 y^2 | 3.4174E-01 | 5.6282E-01 |
| x^2 y^4 | 3.4068E-01 | 5.6210E-01 |
| x^0 y^6 | 1.1346E-01 | 1.8763E-01 |
| x^8 y^0 | 1.7164E-01 | -1.0309E-01 |
| x^6 y^2 | 6.8637E-01 | -4.1265E-01 |
| x^4 y^4 | 1.0301E+00 | -6.1854E-01 |
| x^2 y^6 | 6.8672E-01 | -4.1245E-01 |
| x^0 y^8 | 1.7162E-01 | -1.0332E-01 |
| x^10 y^0 | -2.1801E-01 | 3.7935E-02 |
| x^8 y^2 | -1.0902E+00 | 1.8970E-01 |
| x^6 y^4 | -2.1804E+00 | 3.7944E-01 |
| x^4 y^6 | -2.1806E+00 | 3.7924E-01 |
| x^2 y^8 | -1.0900E+00 | 1.8973E-01 |
| x^0 y^10 | -2.1808E-01 | 3.7959E-02 |
| x^12 y^0 | 1.1812E-01 | -9.2978E-03 |
| x^10 y^2 | 7.0869E-01 | -5.5780E-02 |
| x^8 y^4 | 1.7718E+00 | -1.3948E-01 |
| x^6 y^6 | 2.3623E+00 | -1.8595E-01 |
| x^4 y^8 | 1.7717E+00 | -1.3944E-01 |
| x^2 y^10 | 7.0875E-01 | -5.5790E-02 |
| x^0 y^12 | 1.1813E-01 | -9.2843E-03 |
| x^14 y^0 | -3.6103E-02 | 1.4889E-03 |
| x^12 y^2 | -2.5271E-01 | 1.0422E-02 |
| x^10 y^4 | -7.5815E-01 | 3.1266E-02 |
| x^8 y^6 | -1.2635E+00 | 5.2110E-02 |
| x^6 y^8 | -1.2636E+00 | 5.2115E-02 |
| x^4 y^10 | -7.5815E-01 | 3.1263E-02 |
| x^2 y^12 | -2.5275E-01 | 1.0421E-02 |
| x^0 y^14 | -3.6088E-02 | 1.4889E-03 |
| x^16 y^0 | 6.4611E-03 | -1.4897E-04 |
| x^14 y^2 | 5.1694E-02 | -1.1919E-03 |
| x^12 y^4 | 1.8092E-01 | -4.1714E-03 |
| x^10 y^6 | 3.6186E-01 | -8.3414E-03 |
| x^8 y^8 | 4.5232E-01 | -1.0429E-02 |
| x^6 y^10 | 3.6187E-01 | -8.3410E-03 |
| x^4 y^12 | 1.8092E-01 | -4.1714E-03 |
| x^2 y^14 | 5.1680E-02 | -1.1905E-03 |
| x^0 y^16 | 6.4625E-03 | -1.5076E-04 |
| x^18 y^0 | -6.3527E-04 | 8.423E-06 |
| x^16 y^2 | -5.7157E-03 | 7.5775E-05 |
| x^14 y^4 | -2.2866E-02 | 3.0314E-04 |
| x^12 y^6 | -5.3349E-02 | 7.0764E-04 |
| x^10 y^8 | -8.0035E-02 | 1.0610E-03 |
| x^8 y^10 | -8.0028E-02 | 1.0610E-03 |
| x^6 y^12 | -5.3336E-02 | 7.0798E-04 |
| x^4 y^14 | -2.2867E-02 | 3.0229E-04 |
| x^2 y^16 | -5.7193E-03 | 7.6189E-05 |
| x^0 y^18 | -6.3999E-04 | 8.5230E-06 |
| x^20 y^0 | 2.6653E-05 | -2.0523E-07 |
| x^18 y^2 | 2.6586E-04 | -2.0414E-06 |
| x^16 y^4 | 1.1967E-03 | -9.2116E-06 |
| x^14 y^6 | 3.1943E-03 | -2.4532E-05 |
| x^12 y^8 | 5.5827E-03 | -4.3074E-05 |
| x^10 y^10 | 6.6971E-03 | -5.1645E-05 |
| x^8 y^12 | 5.5907E-03 | -4.2867E-05 |
| x^6 y^14 | 3.2007E-03 | -2.4340E-05 |
| x^4 y^16 | 1.1777E-03 | -9.4238E-06 |
| x^2 y^18 | 2.7549E-04 | -2.0344E-06 |
| x^0 y^20 | 2.7397E-05 | -1.6747E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -4 | mm | 0.51 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 11.84 | mm | 0.0947 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -43.48 | mm | 0.348 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 2.04 | mm | 0.0163 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.2 | mm | 0.051 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -13.16 | mm | 0.105 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.68 | mm | 0.0134 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.44 | mm | 0.0195 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.955) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.7, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.177, 46.0963) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.4 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.399.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- In table 5 the row labels R7 to R16 stand for R5 to R14.
- In table 6 a block of values stands one column too far to the left, from x^4 y^12 to x^12 y^6: the
  printed value under x^4 y^12 belongs to x^2 y^14, that one to x^0 y^16 and so on. The neighboring
  terms only fit in this order, and only then the light focuses. The true value of x^4 y^12 is lost.
  It was taken from x^12 y^4, which has nearly the same value in such round surfaces.
- The stop lies 0.056 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 11.94), `f_element5` (calculated -5.254): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- **Doubtful value** `ih_d`: printed 3, calculated 3.142. No misprint was found that explains it.
- A second AI compared the numbers with the source. What it found is corrected here: the note about
  the shifted columns.
