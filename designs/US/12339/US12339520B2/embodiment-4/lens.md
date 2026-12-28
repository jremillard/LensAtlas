# Wide-angle lens with freeform surfaces, 7 elements, 2.25 mm, f/1.81

- lens: US12339520B2/embodiment-4
- source: US12339520B2
- example: Embodiment 4, tables 10, 11, 12
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.25
- f_number: 1.81
- half_field_deg: 60.2
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Changzhou AAC Raytech Optronics Co., Ltd., from the patent "Camera optical
lens". It has 7 elements with 2 freeform surfaces (XY polynomials up to order 16) and 12 even
aspheres. The focal length is 2.25 mm at f/1.81, with a half field of 60.2 degrees toward the corner
of the image. The free form corrects the distortion of the rectangular image, so x, y and the
diagonal are different.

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
- Entrance pupil diameter 1.245.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.75), (53.45, 0), (54.4018, 46.3333).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.487 | air | S1 in the patent, stop |
| 2 | even asphere | 7.513 | 0.414 | 1.5308 / 55.79 | R1 in the patent, element 1 |
| 3 | even asphere | 1.335 | 0.269 | air | R2 in the patent |
| 4 | even asphere | 2.54 | 0.3 | 1.6359 / 23.82 | R3 in the patent, element 2 |
| 5 | even asphere | 5.368 | 0.26 | air | R4 in the patent |
| 6 | even asphere | 3.975 | 0.364 | 1.5835 / 30.27 | R5 in the patent, element 3 |
| 7 | even asphere | 31.915 | 0.11 | air | R6 in the patent |
| 8 | sphere | infinity | 0.004 | air | S2 in the patent |
| 9 | even asphere | 5.572 | 0.747 | 1.5308 / 55.79 | R7 in the patent, element 4 |
| 10 | even asphere | -2.558 | 0.072 | air | R8 in the patent |
| 11 | even asphere | -2.395 | 0.229 | 1.64 / 23.54 | R9 in the patent, element 5 |
| 12 | even asphere | -4.551 | 0.09 | air | R10 in the patent |
| 13 | sphere | infinity | 0.298 | air | S3 in the patent |
| 14 | even asphere | 26.229 | 1.238 | 1.5346 / 55.69 | R11 in the patent, element 6 |
| 15 | even asphere | -1.002 | 0.03 | air | R12 in the patent |
| 16 | XY polynomial | 29.8 | 0.805 | 1.6153 / 25.94 | R13 in the patent, element 7 |
| 17 | XY polynomial | 0.943 | 0.969 | air | R14 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 19 | sphere | infinity | 0.05 | air | R16 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 2 | 5.178 | 0 | 3.1393E-02 | -9.0851E-03 | 2.0154E-03 | -1.1580E-04 | -4.4504E-05 | -9.7584E-07 |
| 3 | -0.12844 | 0 | -1.6920E-02 | 8.2292E-03 | 1.4031E-02 | -1.5555E-02 | -4.5333E-03 | -8.0675E-04 |
| 4 | -1.6827 | 0 | 2.0605E-02 | 1.5852E-01 | -1.6000E-02 | -4.6797E-02 | 4.4111E-03 | 1.0602E-02 |
| 5 | -89.003 | 5.8333E-03 | 2.2523E-01 | 2.1770E-01 | -6.8234E-02 | 2.0688E-02 | 1.1713E-01 | -7.4181E-02 |
| 6 | -21.691 | 0 | 1.6354E-01 | 7.4419E-02 | -3.4165E-01 | 4.6954E-01 | 9.3574E-02 | -1.0238E+00 |
| 7 | 958.99 | 0 | 1.2025E-01 | -1.5479E-01 | 3.1675E-01 | -2.3703E-01 | -2.3598E-01 | -3.4357E-01 |
| 9 | 22.238 | 0 | 1.0307E-01 | -1.3235E-01 | 2.9659E-01 | -3.1935E-01 | -5.2146E-01 | 1.3840E+00 |
| 10 | 5.0488 | 0 | -5.0885E-02 | -2.7872E-01 | 3.4530E-01 | 5.9791E-02 | -1.1686E+00 | 1.7937E+00 |
| 11 | 4.4892 | 0 | -8.4020E-02 | -1.4254E-01 | 2.3694E-01 | -3.3007E-01 | 8.7104E-02 | 4.4634E-01 |
| 12 | 3.4876 | 0 | -3.3036E-02 | 3.8240E-02 | 1.5836E-02 | -9.0139E-03 | -2.7879E-03 | 9.0127E-03 |
| 14 | -6608.8 | 3.6188E-03 | 6.6119E-03 | -3.4085E-02 | 2.5215E-02 | -4.9030E-03 | -2.3715E-03 | 1.3762E-03 |
| 15 | -3.8261 | -3.7502E-02 | -6.5491E-02 | 3.0964E-02 | -1.3699E-02 | 1.2267E-03 | 3.3373E-03 | -1.3126E-03 |

| surface | A16 | A18 |
|---|---|---|
| 2 | 1.5203E-06 | -6.7563E-08 |
| 3 | 1.2216E-03 | -1.2891E-04 |
| 4 | -6.7885E-03 | 0 |
| 5 | -7.5225E-02 | 0 |
| 6 | 7.7434E-01 | -4.1715E-02 |
| 7 | 1.1337E+00 | -5.9246E-02 |
| 9 | -8.5223E-01 | 3.3414E-02 |
| 10 | -8.1592E-01 | 2.4784E-03 |
| 11 | -3.1064E-01 | 1.1811E-02 |
| 12 | -4.1215E-03 | -2.7733E-05 |
| 14 | -2.1699E-04 | 0 |
| 15 | 1.3728E-04 | 0 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -839850 | -4.6817 |
| x^2 y^0 | 3.1453E-02 | -4.5053E-02 |
| x^0 y^2 | 3.0470E-02 | -4.7285E-02 |
| x^4 y^0 | -6.4692E-02 | -2.9431E-02 |
| x^2 y^2 | -1.2438E-01 | -5.4533E-02 |
| x^0 y^4 | -6.1848E-02 | -2.3424E-02 |
| x^6 y^0 | -1.0537E-02 | 5.4936E-03 |
| x^4 y^2 | -4.0811E-02 | 1.2691E-02 |
| x^2 y^4 | -3.7343E-02 | 9.9803E-03 |
| x^0 y^6 | -1.2834E-02 | 2.0422E-04 |
| x^8 y^0 | 1.1254E-02 | -6.1613E-04 |
| x^6 y^2 | 5.0918E-02 | -1.6617E-03 |
| x^4 y^4 | 7.6610E-02 | 3.9777E-03 |
| x^2 y^6 | 4.3423E-02 | -2.0676E-03 |
| x^0 y^8 | 1.1818E-02 | 2.1298E-03 |
| x^10 y^0 | -2.8897E-03 | 8.6319E-06 |
| x^8 y^2 | -1.5456E-02 | -9.8223E-07 |
| x^6 y^4 | -2.1165E-02 | -1.9112E-03 |
| x^4 y^6 | -3.0748E-02 | -2.5371E-03 |
| x^2 y^8 | -1.1935E-02 | 7.6704E-04 |
| x^0 y^10 | -2.2805E-03 | -7.5199E-04 |
| x^12 y^0 | 2.6871E-04 | 6.3305E-06 |
| x^10 y^2 | 2.1047E-04 | 2.7167E-06 |
| x^8 y^4 | -2.7740E-03 | 3.6336E-04 |
| x^6 y^6 | -6.5899E-03 | 7.5927E-04 |
| x^4 y^8 | 4.8247E-03 | 3.5048E-04 |
| x^2 y^10 | 1.2488E-04 | -2.1322E-04 |
| x^0 y^12 | -2.7586E-04 | 1.0215E-04 |
| x^14 y^0 | -1.3015E-05 | -7.9428E-07 |
| x^12 y^2 | 6.2564E-04 | 2.0316E-06 |
| x^10 y^4 | 1.6122E-03 | -3.3924E-05 |
| x^8 y^6 | 5.9748E-03 | -8.3524E-05 |
| x^6 y^8 | 2.4082E-03 | -8.9716E-05 |
| x^4 y^10 | 1.2695E-04 | -2.8355E-06 |
| x^2 y^12 | 3.4395E-04 | 2.7135E-05 |
| x^0 y^14 | 1.0911E-04 | -4.9676E-06 |
| x^16 y^0 | 2.1236E-06 | 3.0226E-08 |
| x^14 y^2 | -7.6470E-05 | -1.7801E-07 |
| x^12 y^4 | -1.2954E-04 | 1.1832E-06 |
| x^10 y^6 | -7.4856E-04 | 3.4512E-06 |
| x^8 y^8 | -7.0973E-04 | 5.0037E-06 |
| x^6 y^10 | -1.7414E-04 | 2.9946E-06 |
| x^4 y^12 | -7.0622E-05 | -1.6581E-06 |
| x^2 y^14 | -3.1813E-05 | -1.1805E-06 |
| x^0 y^16 | -5.4906E-06 | -5.2908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.25 | mm | 0.009 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.12 | mm | 0.025 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 7.62 | mm | 0.061 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 7.699 | mm | 0.0616 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.401 | mm | 0.0272 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.179 | mm | 0.0654 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.7 | mm | 0.051 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -1.923 | mm | 0.0154 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.75) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.45, 0) deg | 3.2 | mm | 0.064 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.4018, 46.3333) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.46 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.459.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent says that the d line is green light of 550 nm. The Abbe numbers are for the usual d
  line, 587.6 nm, which is used here.
- **Misprints corrected**: surface 14 (R11 in the patent), A16: 2.1699E-04 is printed, -2.1699E-04
  is used. The axis does not change, but the image height in y is 1.98 mm with the printed sign and
  2.37 mm with this one; the patent says 2.4. Embodiment 2, a similar lens, has the minus as well.
- **Doubtful value** `f` (calculated 2.261): the focal lengths of this patent do not belong to the d
  line, although the table gives indices without naming another line. With the indices at 0.555 µm,
  estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source. What it found is corrected here: notes.
