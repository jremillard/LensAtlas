# Miniature camera lens with freeform surfaces, 5 elements, 8.85 mm, f/2.23

- lens: US11747592B2/embodiment-3
- source: US11747592B2
- example: Embodiment 3, tables 7, 8, 9
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.85
- f_number: 2.23
- half_field_deg: 13.715
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 8.85 mm at f/2.23, with a half field of 13.715 degrees toward the corner of the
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
- Entrance pupil diameter 3.969.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.435), (11.115, 0), (11.0475, 8.3307).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.979 | air | S1 in the patent, stop |
| 2 | even asphere | 2.305 | 1.859 | 1.5438 / 56.03 | R1 in the patent, element 1 |
| 3 | even asphere | -8.62 | 0.136 | air | R2 in the patent |
| 4 | even asphere | -8.034 | 0.261 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 5.306 | 1.177 | air | R4 in the patent |
| 6 | even asphere | 7.142 | 0.4 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -18.389 | 0.05 | air | R6 in the patent |
| 8 | even asphere | 6.212 | 0.25 | 1.5438 / 56.03 | R7 in the patent, element 4 |
| 9 | even asphere | 1.609 | 1.885 | air | R8 in the patent |
| 10 | XY polynomial | -16.816 | 0.743 | 1.5346 / 55.69 | R9 in the patent, element 5 |
| 11 | XY polynomial | -12.18 | 0.5 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.34 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.091538 | -4.0215E-04 | 5.2431E-04 | -9.4662E-04 | 7.7483E-04 | -3.4918E-04 | 7.8925E-05 | -7.5351E-06 |
| 3 | 13.009 | -3.1679E-02 | 7.0681E-02 | -5.8494E-02 | 2.9357E-02 | -8.9782E-03 | 1.5199E-03 | -1.0887E-04 |
| 4 | -10.09 | -8.3874E-02 | 1.7640E-01 | -1.7249E-01 | 1.0691E-01 | -4.2104E-02 | 1.0072E-02 | -1.3020E-03 |
| 5 | 8.7318 | -6.0068E-02 | 1.1886E-01 | -1.1896E-01 | 7.6527E-02 | -2.9406E-02 | 6.1046E-03 | -4.4860E-04 |
| 6 | -27.122 | -3.2692E-02 | -4.9415E-02 | 3.7328E-02 | -6.5007E-02 | 5.6442E-02 | -2.3439E-02 | 3.8979E-03 |
| 7 | -10 | -1.1090E-01 | 1.4936E-01 | -2.3844E-01 | 2.0151E-01 | -9.6292E-02 | 2.4193E-02 | -2.4021E-03 |
| 8 | -7.0667 | -3.0669E-01 | 5.4625E-01 | -6.5146E-01 | 5.2652E-01 | -2.6882E-01 | 7.7614E-02 | -9.9554E-03 |
| 9 | -7.0552 | -3.6763E-02 | 1.7688E-01 | -2.1424E-01 | 1.6601E-01 | -8.3681E-02 | 2.4452E-02 | -3.0855E-03 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 6.7214E-05 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 1.5147E-04 |
| 9 | 0 |

| term | surface 10 | surface 11 |
|---|---|---|
| K | 9.9903 | 6.8871 |
| x^4 y^0 | -2.9340E-02 | -4.3489E-02 |
| x^2 y^2 | -5.8237E-02 | -8.6816E-02 |
| x^0 y^4 | -2.8974E-02 | -4.2873E-02 |
| x^6 y^0 | 1.0690E-02 | 8.7747E-03 |
| x^4 y^2 | 3.1822E-02 | 2.6475E-02 |
| x^2 y^4 | 3.2380E-02 | 2.7112E-02 |
| x^0 y^6 | 1.0632E-02 | 8.7270E-03 |
| x^8 y^0 | -2.5850E-03 | 3.0000E-03 |
| x^6 y^2 | -1.0262E-02 | 1.1676E-02 |
| x^4 y^4 | -1.5417E-02 | 1.7682E-02 |
| x^2 y^6 | -1.0146E-02 | 1.1764E-02 |
| x^0 y^8 | -2.6202E-03 | 2.8483E-03 |
| x^10 y^0 | -5.9593E-04 | -6.6246E-03 |
| x^8 y^2 | -2.9939E-03 | -3.3056E-02 |
| x^6 y^4 | -6.0732E-03 | -6.6299E-02 |
| x^4 y^6 | -5.9295E-03 | -6.6098E-02 |
| x^2 y^8 | -2.9641E-03 | -3.3000E-02 |
| x^0 y^10 | -6.1454E-04 | -6.6118E-03 |
| x^12 y^0 | 8.9871E-04 | 4.3241E-03 |
| x^10 y^2 | 5.3940E-03 | 2.5963E-02 |
| x^8 y^4 | 1.3421E-02 | 6.4899E-02 |
| x^6 y^6 | 1.7923E-02 | 8.6495E-02 |
| x^4 y^8 | 1.3520E-02 | 6.4952E-02 |
| x^2 y^10 | 5.4267E-03 | 2.5982E-02 |
| x^0 y^12 | 9.1576E-04 | 4.3406E-03 |
| x^14 y^0 | -3.3385E-04 | -1.5587E-03 |
| x^12 y^2 | -2.3332E-03 | -1.0909E-02 |
| x^10 y^4 | -7.0232E-03 | -3.2732E-02 |
| x^8 y^6 | -1.1711E-02 | -5.4550E-02 |
| x^6 y^8 | -1.1695E-02 | -5.4564E-02 |
| x^4 y^10 | -6.9713E-03 | -3.2716E-02 |
| x^2 y^12 | -2.3048E-03 | -1.0912E-02 |
| x^0 y^14 | -3.2028E-04 | -1.5540E-03 |
| x^16 y^0 | 5.5239E-05 | 3.3052E-04 |
| x^14 y^2 | 4.4180E-04 | 2.6432E-03 |
| x^12 y^4 | 1.5435E-03 | 9.2509E-03 |
| x^10 y^6 | 3.0885E-03 | 1.8502E-02 |
| x^8 y^8 | 3.8569E-03 | 2.3129E-02 |
| x^6 y^10 | 3.0894E-03 | 1.8494E-02 |
| x^4 y^12 | 1.5586E-03 | 9.2534E-03 |
| x^2 y^14 | 4.4868E-04 | 2.6380E-03 |
| x^0 y^16 | 5.8513E-05 | 3.3180E-04 |
| x^18 y^0 | -3.3862E-06 | -3.8909E-05 |
| x^16 y^2 | -3.0788E-05 | -3.5055E-04 |
| x^14 y^4 | -1.2341E-04 | -1.4020E-03 |
| x^12 y^6 | -2.8405E-04 | -3.2728E-03 |
| x^10 y^8 | -4.2562E-04 | -4.9080E-03 |
| x^8 y^10 | -4.3164E-04 | -4.9070E-03 |
| x^6 y^12 | -2.9236E-04 | -3.2736E-03 |
| x^4 y^14 | -1.2467E-04 | -1.4018E-03 |
| x^2 y^16 | -3.5095E-05 | -3.5194E-04 |
| x^0 y^18 | -6.3317E-06 | -3.8698E-05 |
| x^20 y^0 | 0 | 1.9897E-06 |
| x^18 y^2 | 0 | 1.9850E-05 |
| x^16 y^4 | 0 | 8.9662E-05 |
| x^14 y^6 | 0 | 2.3809E-04 |
| x^12 y^8 | 0 | 4.1644E-04 |
| x^10 y^10 | 0 | 5.0111E-04 |
| x^8 y^12 | 0 | 4.2011E-04 |
| x^6 y^14 | 0 | 2.4054E-04 |
| x^4 y^16 | 0 | 9.1519E-05 |
| x^2 y^18 | 0 | 2.0324E-05 |
| x^0 y^20 | 0 | 1.7526E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.85 | mm | 0.0354 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.547 | mm | 0.0284 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -4.755 | mm | 0.038 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 7.763 | mm | 0.0621 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -4.056 | mm | 0.0324 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 78.02 | mm | 0.624 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 8.435) deg | 1.32 | mm | 0.0264 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (11.115, 0) deg | 1.76 | mm | 0.0352 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (11.0475, 8.3307) deg | 2.2 | mm | 0.044 | printed | tables and text next to them |

## Printed but not compared

- Total length 7.811 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 7.811.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.979 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -4.797), `f_element3` (calculated 7.831): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
