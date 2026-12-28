# Wide-angle lens with freeform surfaces, 7 elements, 1.8 mm, f/1.95

- lens: US12001080B2/embodiment-4
- source: US12001080B2
- example: Embodiment 4, tables 10, 11, 12
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.95
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
7 elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.8 mm at f/1.95, with a half field of 60 degrees toward the corner of the image. The free
form corrects the distortion of the rectangular image, so x, y and the diagonal are different.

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
- Entrance pupil diameter 0.923.
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.915), (53.645, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.802 | 0.816 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 4.409 | 0.639 | air | R2 in the patent |
| 3 | XY polynomial | 2.008 | 0.3 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | XY polynomial | 3.41 | 0.211 | air | R4 in the patent |
| 5 | sphere | infinity | -0.039 | air | S1 in the patent, stop |
| 6 | even asphere | 2.972 | 0.853 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -1.723 | 0.087 | air | R6 in the patent |
| 8 | even asphere | -5.867 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 6.874 | 0.102 | air | R8 in the patent |
| 10 | even asphere | 21.748 | 0.58 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -14.466 | 0.248 | air | R10 in the patent |
| 12 | even asphere | -5.492 | 0.433 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -1.47 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 0.973 | 0.398 | 1.6032 / 28.29 | R13 in the patent, element 7 |
| 15 | even asphere | 0.684 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.382 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -25 | 8.1541E-02 | -3.9946E-02 | 1.6573E-02 | -5.0816E-03 | 1.0763E-03 | -1.4676E-04 | 1.1649E-05 |
| 2 | -9.5651 | 3.5528E-01 | -2.7686E-01 | 4.9520E-01 | -8.1376E-01 | 1.1546E+00 | -1.1503E+00 | 6.8010E-01 |
| 6 | -0.71074 | 1.2603E-01 | 1.3575E-02 | -5.1720E-01 | 2.0846E+00 | -5.9068E+00 | 1.1577E+01 | -1.4320E+01 |
| 7 | 1.0178 | 4.4710E-02 | -1.1258E+00 | 7.0181E+00 | -2.9748E+01 | 8.1836E+01 | -1.4175E+02 | 1.4892E+02 |
| 8 | 9.7465 | -1.3791E-02 | -1.1237E+00 | 4.7413E+00 | -1.5700E+01 | 3.1587E+01 | -3.5728E+01 | 1.9627E+01 |
| 9 | 10 | -7.2266E-04 | -5.4627E-01 | 2.6499E+00 | -7.2924E+00 | 1.2190E+01 | -1.2441E+01 | 7.5932E+00 |
| 10 | -10 | -1.2707E-01 | -2.8813E-01 | 1.5543E+00 | -2.5365E+00 | 1.3888E+00 | 1.1808E+00 | -2.1852E+00 |
| 11 | 9.0152 | -5.1668E-02 | -9.7247E-02 | -1.0919E+00 | 3.8091E+00 | -6.3964E+00 | 6.4941E+00 | -4.0231E+00 |
| 12 | 10 | 5.9522E-01 | -9.3084E-01 | 1.1160E+00 | -1.2602E+00 | 1.1004E+00 | -7.2948E-01 | 3.5046E-01 |
| 13 | -0.30358 | 3.5545E-01 | -9.7860E-02 | 3.6209E-01 | -1.0986E+00 | 1.3014E+00 | -8.2611E-01 | 2.9945E-01 |
| 14 | -2.5197 | -3.1678E-01 | 1.4936E-01 | -8.8753E-02 | 4.3963E-02 | -7.9640E-03 | -1.7880E-03 | 1.0007E-03 |
| 15 | -2.5279 | -2.4631E-01 | 1.6614E-01 | -9.2106E-02 | 4.0016E-02 | -1.2431E-02 | 2.5763E-03 | -3.3456E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.2486E-07 | 1.8496E-09 |
| 2 | -1.9207E-01 | 1.4517E-02 |
| 6 | 9.6107E+00 | -2.5849E+00 |
| 7 | -8.6621E+01 | 2.1387E+01 |
| 8 | -2.7794E+00 | -8.5906E-01 |
| 9 | -2.5544E+00 | 3.6448E-01 |
| 10 | 1.2081E+00 | -2.3996E-01 |
| 11 | 1.3957E+00 | -2.0630E-01 |
| 12 | -1.0708E-01 | 1.5045E-02 |
| 13 | -5.8442E-02 | 4.7772E-03 |
| 14 | -1.5362E-04 | 8.0815E-06 |
| 15 | 2.4490E-05 | -7.6785E-07 |

| term | surface 3 | surface 4 |
|---|---|---|
| K | -5.897 | 6.1679 |
| x^4 y^0 | 2.2216E-01 | 1.8812E-01 |
| x^2 y^2 | 4.4527E-01 | 3.7840E-01 |
| x^0 y^4 | 2.2212E-01 | 1.8851E-01 |
| x^6 y^0 | -2.6566E-01 | 2.7805E-02 |
| x^4 y^2 | -8.0313E-01 | 3.9974E-02 |
| x^2 y^4 | -7.9087E-01 | 1.1024E-01 |
| x^0 y^6 | -2.6348E-01 | 2.3689E-02 |
| x^8 y^0 | 1.0300E+00 | -7.9830E-01 |
| x^6 y^2 | 4.1236E+00 | -3.0258E+00 |
| x^4 y^4 | 6.1298E+00 | -4.8281E+00 |
| x^2 y^6 | 4.1179E+00 | -3.3516E+00 |
| x^0 y^8 | 1.0136E+00 | -7.7727E-01 |
| x^10 y^0 | -3.9751E+00 | 2.5528E+00 |
| x^8 y^2 | -1.9876E+01 | 1.3305E+01 |
| x^6 y^4 | -3.9584E+01 | 2.3134E+01 |
| x^4 y^6 | -3.9938E+01 | 2.6778E+01 |
| x^2 y^8 | -1.9876E+01 | 1.2539E+01 |
| x^0 y^10 | -3.9404E+00 | 2.4815E+00 |
| x^12 y^0 | 8.2596E+00 | -4.9963E+00 |
| x^10 y^2 | 4.9582E+01 | -3.3086E+01 |
| x^8 y^4 | 1.2364E+02 | -6.9913E+01 |
| x^6 y^6 | 1.6546E+02 | -8.6955E+01 |
| x^4 y^8 | 1.2459E+02 | -8.2488E+01 |
| x^2 y^10 | 4.9400E+01 | -2.6505E+01 |
| x^0 y^12 | 8.2669E+00 | -4.9523E+00 |
| x^14 y^0 | -9.5902E+00 | 4.1475E+00 |
| x^12 y^2 | -6.7228E+01 | 3.2255E+01 |
| x^10 y^4 | -2.0147E+02 | 8.7391E+01 |
| x^8 y^6 | -3.3576E+02 | 1.2058E+02 |
| x^6 y^8 | -3.3565E+02 | 1.3351E+02 |
| x^4 y^10 | -2.0134E+02 | 9.8290E+01 |
| x^2 y^12 | -6.7582E+01 | 2.3059E+01 |
| x^0 y^14 | -9.6656E+00 | 4.2820E+00 |
| x^16 y^0 | 4.5633E+00 | 0 |
| x^14 y^2 | 3.6476E+01 | 0 |
| x^12 y^4 | 1.2909E+02 | 0 |
| x^10 y^6 | 2.5398E+02 | 0 |
| x^8 y^8 | 3.2399E+02 | 0 |
| x^6 y^10 | 2.4989E+02 | 0 |
| x^4 y^12 | 1.3080E+02 | 0 |
| x^2 y^14 | 3.7429E+01 | 0 |
| x^0 y^16 | 4.4856E+00 | 0 |
| x^18 y^0 | 1.0856E+00 | 0 |
| x^16 y^2 | 1.0298E+01 | 0 |
| x^14 y^4 | 3.9989E+01 | 0 |
| x^12 y^6 | 9.0127E+01 | 0 |
| x^10 y^8 | 1.4440E+02 | 0 |
| x^8 y^10 | 1.3528E+02 | 0 |
| x^6 y^12 | 8.4123E+01 | 0 |
| x^4 y^14 | 4.2376E+01 | 0 |
| x^2 y^16 | 1.1314E+01 | 0 |
| x^0 y^18 | 1.4044E+00 | 0 |
| x^20 y^0 | -1.2764E+00 | 0 |
| x^18 y^2 | -1.3245E+01 | 0 |
| x^16 y^4 | -6.0486E+01 | 0 |
| x^14 y^6 | -1.5293E+02 | 0 |
| x^12 y^8 | -2.7845E+02 | 0 |
| x^10 y^10 | -3.4532E+02 | 0 |
| x^8 y^12 | -2.5479E+02 | 0 |
| x^6 y^14 | -1.4186E+02 | 0 |
| x^4 y^16 | -7.2968E+01 | 0 |
| x^2 y^18 | -1.4776E+01 | 0 |
| x^0 y^20 | -1.4621E+00 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.016 | mm | 0.0241 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 6.745 | mm | 0.054 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.134 | mm | 0.0171 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -4.575 | mm | 0.0366 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 15.997 | mm | 0.128 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 3.541 | mm | 0.0283 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -7.886 | mm | 0.0631 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.915) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.645, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.1 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.1.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.039 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 6.809), `f_element4` (calculated -4.62): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
