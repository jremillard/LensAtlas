# Wide-angle lens with freeform surfaces, 7 elements, 2.135 mm, f/2

- lens: US11698511B2/embodiment-4
- source: US11698511B2
- example: Embodiment 4, tables 10, 11, 12
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.135
- f_number: 2
- half_field_deg: 56.58
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd., from the patent "Camera optical lens". It has 7
elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 2.135 mm at f/2, with a half field of 56.58 degrees toward the corner of the image. The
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
- Entrance pupil diameter 1.068.
- Fields, field angle in deg as (x, y): (0, 0), (0, 39.675), (48.44, 0), (50.4825, 42.2789).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.615 | 0.255 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 6.948 | 0.11 | air | R2 in the patent |
| 3 | even asphere | 1.874 | 0.232 | 1.64 / 23.54 | R3 in the patent, element 2 |
| 4 | even asphere | 2.468 | 0.435 | air | R4 in the patent |
| 5 | sphere | infinity | 0.031 | air | S1 in the patent, stop |
| 6 | even asphere | 1.907 | 0.487 | 1.55 / 56.1 | R5 in the patent, element 3 |
| 7 | even asphere | -2.327 | 0.217 | air | R6 in the patent |
| 8 | even asphere | -11.744 | 0.22 | 1.67 / 20.4 | R7 in the patent, element 4 |
| 9 | even asphere | 3.154 | 0.062 | air | R8 in the patent |
| 10 | even asphere | -18.555 | 0.321 | 1.55 / 56.1 | R9 in the patent, element 5 |
| 11 | even asphere | -4.183 | 0.109 | air | R10 in the patent |
| 12 | XY polynomial | -7.24 | 0.598 | 1.55 / 56.1 | R11 in the patent, element 6 |
| 13 | XY polynomial | -1.413 | 0.287 | air | R12 in the patent |
| 14 | even asphere | 1.277 | 0.52 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | 0.746 | 0.501 | air | R14 in the patent |
| 16 | sphere | infinity | 0.221 | 1.52 / 64.2 | R15 in the patent |
| 17 | sphere | infinity | 0.324 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -44.598 | 2.9540E-01 | -3.7898E-01 | 3.3781E-01 | -2.1376E-01 | 8.6785E-02 | -2.0222E-02 | 2.1346E-03 |
| 2 | 18.215 | 6.5068E-01 | -7.5338E-01 | 2.4657E-01 | 1.3253E+00 | -2.9750E+00 | 2.3063E+00 | -5.9350E-01 |
| 3 | 1.517 | -9.9961E-03 | 9.2307E-02 | -1.8901E-03 | -6.2891E-02 | -6.1568E-02 | -3.3122E-02 | -2.6347E-03 |
| 4 | 5.1147 | -5.6630E-02 | 3.9301E-01 | -1.7415E-01 | -2.8915E-01 | -8.8132E-02 | 1.0463E+00 | 1.6375E+00 |
| 6 | 2.6085 | 2.5220E-02 | -2.4529E-01 | 2.0957E-01 | 7.7927E-01 | 6.3313E-01 | -8.0893E+00 | -3.7159E+00 |
| 7 | 6.4037 | -1.1489E-01 | 2.0291E-01 | 3.8619E-02 | -2.1816E-01 | -1.7309E-01 | 1.8000E+00 | 1.6394E+00 |
| 8 | 190.32 | -9.1245E-01 | 2.7160E+00 | -1.4070E+01 | 6.9393E+01 | -2.4866E+02 | 5.8271E+02 | -8.0730E+02 |
| 9 | -48.907 | -6.6137E-01 | 2.4851E+00 | -8.7205E+00 | 2.1216E+01 | -3.3185E+01 | 3.6153E+01 | -2.7454E+01 |
| 10 | 400.1 | -3.1206E-01 | 2.0906E+00 | -8.2147E+00 | 2.1070E+01 | -3.4286E+01 | 3.6453E+01 | -2.4951E+01 |
| 11 | 5.7049 | -2.3446E-02 | 5.2541E-02 | -2.7682E-03 | 2.8948E-03 | 5.9636E-03 | -1.3431E-03 | -1.2169E-02 |
| 14 | -10.815 | -3.4169E-01 | 2.8424E-01 | -1.1841E-01 | -1.9341E-01 | 3.8454E-01 | -3.2599E-01 | 1.5168E-01 |
| 15 | -3.8939 | -1.8322E-01 | 1.6566E-01 | -1.1493E-01 | 5.5886E-02 | -1.8692E-02 | 4.1764E-03 | -5.9211E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.5416E-05 | -3.7498E-06 |
| 2 | -2.1913E-02 | 1.7675E-02 |
| 3 | 4.1930E-03 | -3.7748E-02 |
| 4 | 7.7255E-01 | -5.7115E+00 |
| 6 | 4.4828E+01 | -4.1300E+01 |
| 7 | -9.6606E+00 | 8.5567E+00 |
| 8 | 5.7970E+02 | -1.5825E+02 |
| 9 | 1.1987E+01 | -1.9139E+00 |
| 10 | 9.8665E+00 | -1.7680E+00 |
| 11 | -1.1791E-02 | -1.8711E-03 |
| 14 | -3.6717E-02 | 3.5785E-03 |
| 15 | 4.8015E-05 | -1.6935E-06 |

| term | surface 12 | surface 13 |
|---|---|---|
| K | -109.22 | -0.35651 |
| x^4 y^0 | 4.1146E-02 | -2.2332E-01 |
| x^2 y^2 | 8.2799E-02 | -4.5129E-01 |
| x^0 y^4 | 4.1237E-02 | -2.2348E-01 |
| x^6 y^0 | 8.0126E-04 | 1.1990E+00 |
| x^4 y^2 | -1.6639E-04 | 3.5969E+00 |
| x^2 y^4 | 1.1574E-03 | 3.5982E+00 |
| x^0 y^6 | 7.6166E-04 | 1.1992E+00 |
| x^8 y^0 | 1.1232E-03 | -2.7762E+00 |
| x^6 y^2 | 1.9497E-03 | -1.1104E+01 |
| x^4 y^4 | 3.9934E-03 | -1.6653E+01 |
| x^2 y^6 | 2.2746E-03 | -1.1104E+01 |
| x^0 y^8 | 1.0715E-03 | -2.7759E+00 |
| x^10 y^0 | 1.9962E-03 | 4.7067E+00 |
| x^8 y^2 | 7.9043E-03 | 2.3533E+01 |
| x^6 y^4 | 1.6654E-02 | 4.7070E+01 |
| x^4 y^6 | 1.9189E-02 | 4.7067E+01 |
| x^2 y^8 | 7.3924E-03 | 2.3533E+01 |
| x^0 y^10 | 1.9582E-03 | 4.7067E+00 |
| x^12 y^0 | -8.1415E-04 | -5.4166E+00 |
| x^10 y^2 | -5.9718E-03 | -3.2500E+01 |
| x^8 y^4 | -1.3011E-02 | -8.1248E+01 |
| x^6 y^6 | -1.2528E-02 | -1.0833E+02 |
| x^4 y^8 | -1.4160E-02 | -8.1251E+01 |
| x^2 y^10 | -6.9777E-03 | -3.2500E+01 |
| x^0 y^12 | -8.2614E-04 | -5.4173E+00 |
| x^14 y^0 | -7.0842E-03 | 4.1000E+00 |
| x^12 y^2 | -5.0187E-02 | 2.8700E+01 |
| x^10 y^4 | -1.4616E-01 | 8.6100E+01 |
| x^8 y^6 | -2.3831E-01 | 1.4350E+02 |
| x^6 y^8 | -2.4364E-01 | 1.4350E+02 |
| x^4 y^10 | -1.5102E-01 | 8.6099E+01 |
| x^2 y^12 | -5.0639E-02 | 2.8700E+01 |
| x^0 y^14 | -7.0710E-03 | 4.1002E+00 |
| x^16 y^0 | -9.8471E-04 | -1.9338E+00 |
| x^14 y^2 | -7.8724E-03 | -1.5470E+01 |
| x^12 y^4 | -2.2669E-02 | -5.4146E+01 |
| x^10 y^6 | -4.0526E-02 | -1.0829E+02 |
| x^8 y^8 | -5.6677E-02 | -1.3537E+02 |
| x^6 y^10 | -5.3199E-02 | -1.0829E+02 |
| x^4 y^12 | -2.8121E-02 | -5.4146E+01 |
| x^2 y^14 | -7.4137E-03 | -1.5470E+01 |
| x^0 y^16 | -9.5236E-04 | -1.9336E+00 |
| x^18 y^0 | 5.7908E-03 | 5.0891E-01 |
| x^16 y^2 | 5.2448E-02 | 4.5802E+00 |
| x^14 y^4 | 2.1464E-01 | 1.8320E+01 |
| x^12 y^6 | 4.9969E-01 | 4.2748E+01 |
| x^10 y^8 | 7.3741E-01 | 6.4121E+01 |
| x^8 y^10 | 7.3760E-01 | 6.4120E+01 |
| x^6 y^12 | 4.9048E-01 | 4.2748E+01 |
| x^4 y^14 | 2.1166E-01 | 1.8321E+01 |
| x^2 y^16 | 5.4324E-02 | 4.5801E+00 |
| x^0 y^18 | 5.8463E-03 | 5.0892E-01 |
| x^20 y^0 | -4.7603E-03 | -5.6593E-02 |
| x^18 y^2 | -4.7085E-02 | -5.6590E-01 |
| x^16 y^4 | -2.0723E-01 | -2.5470E+00 |
| x^14 y^6 | -5.6538E-01 | -6.7917E+00 |
| x^12 y^8 | -1.0412E+00 | -1.1881E+01 |
| x^10 y^10 | -1.2105E+00 | -1.4260E+01 |
| x^8 y^12 | -9.8927E-01 | -1.1884E+01 |
| x^6 y^14 | -5.6178E-01 | -6.7897E+00 |
| x^4 y^16 | -2.0553E-01 | -2.5457E+00 |
| x^2 y^18 | -4.3390E-02 | -5.6620E-01 |
| x^0 y^20 | -4.6893E-03 | -5.6567E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.135 | mm | 0.00854 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.443 | mm | 0.0275 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 10.444 | mm | 0.0836 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 1.979 | mm | 0.0158 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.647 | mm | 0.0292 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 9.7 | mm | 0.0776 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 3.066 | mm | 0.0245 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -5.027 | mm | 0.0402 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 39.675) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (48.44, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (50.4825, 42.2789) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.93 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.93.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful values** `f_element2` (calculated 10.56), `f_element4` (calculated -3.689): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
