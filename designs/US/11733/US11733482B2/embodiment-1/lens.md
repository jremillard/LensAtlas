# Miniature camera lens with freeform surfaces, 6 elements, 4.251 mm, f/1.85

- lens: US11733482B2/embodiment-1
- source: US11733482B2
- example: Embodiment 1, tables 1, 2, 3
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.251
- f_number: 1.85
- half_field_deg: 42.495
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 12) and 10 even aspheres. The
focal length is 4.251 mm at f/1.85, with a half field of 42.495 degrees toward the corner of the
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
- Stop: surface 3.
- Entrance pupil diameter 2.298.
- Fields, field angle in deg as (x, y): (0, 0), (0, 29.22), (36.835, 0), (36.2391, 28.7977).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | 2.193 | 0.643 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | XY polynomial | 8.723 | 0.038 | air | R2 in the patent |
| 3 | sphere | infinity | 0.031 | air | S1 in the patent, stop |
| 4 | even asphere | 3.934 | 0.27 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 5 | even asphere | 3.099 | 0.546 | air | R4 in the patent |
| 6 | even asphere | -31.701 | 0.616 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | 5.574 | 0.102 | air | R6 in the patent |
| 8 | even asphere | 2.684 | 0.311 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 1.706 | 0.114 | air | R8 in the patent |
| 10 | even asphere | 2.798 | 1.059 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -1.427 | 0.595 | air | R10 in the patent |
| 12 | even asphere | -9.986 | 0.492 | 1.5438 / 56.03 | R11 in the patent, element 6 |
| 13 | even asphere | 1.669 | 0.5 | air | R12 in the patent |
| 14 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R13 in the patent |
| 15 | sphere | infinity | 0.372 | air | R14 in the patent, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -7.4461 | -7.2452E-02 | 9.6757E-02 | -6.4432E-02 | 2.5637E-02 | -1.0131E-03 | 0 | 0 |
| 5 | -3.5456 | -2.1477E-02 | 5.0801E-02 | -7.4049E-02 | 1.2513E-01 | -1.1086E-01 | 4.2032E-02 | 0 |
| 6 | 85 | -4.5160E-02 | 5.4146E-03 | -1.8222E-01 | 5.6310E-01 | -9.9780E-01 | 1.0069E+00 | -5.5035E-01 |
| 7 | -75.944 | -3.2372E-01 | 9.5024E-01 | -2.0083E+00 | 2.5610E+00 | -2.0877E+00 | 1.0464E+00 | -2.9321E-01 |
| 8 | -61.495 | -4.3191E-01 | 1.0980E+00 | -2.0849E+00 | 2.4995E+00 | -2.0240E+00 | 1.1049E+00 | -3.9104E-01 |
| 9 | -29.803 | -3.3140E-01 | 7.0569E-01 | -1.0465E+00 | 9.6568E-01 | -5.8505E-01 | 2.3593E-01 | -6.1655E-02 |
| 10 | -60.226 | -1.9298E-01 | 4.0326E-01 | -5.0124E-01 | 3.7638E-01 | -1.7806E-01 | 5.3041E-02 | -9.6099E-03 |
| 11 | -2.4879 | -2.2011E-02 | 2.6391E-05 | 7.4505E-03 | -5.7929E-03 | 3.4891E-03 | -1.1868E-03 | 2.1427E-04 |
| 12 | 7.3587 | -8.4480E-02 | 2.5429E-02 | -6.0356E-03 | 1.6852E-03 | -3.3535E-04 | 3.9770E-05 | -2.7162E-06 |
| 13 | -5.557 | -6.1545E-02 | 2.3450E-02 | -6.7600E-03 | 1.3597E-03 | -1.8714E-04 | 1.6990E-05 | -9.6110E-07 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 1.2612E-01 | 0 |
| 7 | 3.5290E-02 | 0 |
| 8 | 8.1796E-02 | -7.7067E-03 |
| 9 | 9.5027E-03 | -6.5388E-04 |
| 10 | 9.6649E-04 | -4.1411E-05 |
| 11 | -1.9502E-05 | 7.0682E-07 |
| 12 | 9.8956E-08 | -1.4839E-09 |
| 13 | 3.0626E-08 | -4.2143E-10 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -0.31979 | -89.817 |
| x^4 y^0 | 5.4411E-03 | -5.6605E-02 |
| x^2 y^2 | 1.0468E-02 | -1.1366E-01 |
| x^0 y^4 | 5.4428E-03 | -5.6820E-02 |
| x^6 y^0 | -2.5898E-03 | 8.1530E-02 |
| x^4 y^2 | -6.8102E-03 | 2.4499E-01 |
| x^2 y^4 | -7.6550E-03 | 2.4535E-01 |
| x^0 y^6 | -2.6623E-03 | 8.1967E-02 |
| x^8 y^0 | 1.7552E-03 | -7.9604E-02 |
| x^6 y^2 | 6.3277E-03 | -3.1845E-01 |
| x^4 y^4 | 1.0721E-02 | -4.7719E-01 |
| x^2 y^6 | 7.3100E-03 | -3.1880E-01 |
| x^0 y^8 | 1.7676E-03 | -7.9692E-02 |
| x^10 y^0 | -1.6429E-03 | 3.8732E-02 |
| x^8 y^2 | -8.2355E-03 | 1.9396E-01 |
| x^6 y^4 | -1.7589E-02 | 3.8510E-01 |
| x^4 y^6 | -1.8000E-02 | 3.8452E-01 |
| x^2 y^8 | -8.0641E-03 | 1.9310E-01 |
| x^0 y^10 | -1.5584E-03 | 3.8392E-02 |
| x^12 y^0 | -7.5759E-04 | -8.2440E-03 |
| x^10 y^2 | -4.3357E-03 | -4.9524E-02 |
| x^8 y^4 | -1.0569E-02 | -1.2218E-01 |
| x^6 y^6 | -1.3636E-02 | -1.6182E-01 |
| x^4 y^8 | -1.0712E-02 | -1.2119E-01 |
| x^2 y^10 | -4.7059E-03 | -4.8960E-02 |
| x^0 y^12 | -7.9702E-04 | -8.0400E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.251 | mm | 0.017 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 5.178 | mm | 0.0414 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -24.438 | mm | 0.196 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -8.621 | mm | 0.069 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -7.812 | mm | 0.0625 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 1.897 | mm | 0.0152 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.58 | mm | 0.0206 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 29.22) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (36.835, 0) deg | 3.2 | mm | 0.064 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (36.2391, 28.7977) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful values** `f_element2` (calculated -24.7), `f_element4` (calculated -7.902): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.5461 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source. What it found is corrected here: the polynomial
  order in the description.
