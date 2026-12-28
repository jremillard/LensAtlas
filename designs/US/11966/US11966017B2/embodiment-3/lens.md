# Wide-angle lens with freeform surfaces, 7 elements, 1.817 mm, f/1.85

- lens: US11966017B2/embodiment-3
- source: US11966017B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.817
- f_number: 1.85
- half_field_deg: 60.615
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
7 elements with 2 freeform surfaces (XY polynomials up to order 16) and 12 even aspheres. The focal
length is 1.817 mm at f/1.85, with a half field of 60.615 degrees toward the corner of the image.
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
- Stop: surface 3.
- Entrance pupil diameter 0.982.
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.17), (52.695, 0), (54.858, 46.8158).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | 34.157 | 0.384 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | 1.725 | 1.563 | air | R2 in the patent |
| 3 | sphere | infinity | -0.134 | air | S1 in the patent, stop |
| 4 | even asphere | 2.006 | 0.424 | 1.551 / 45 | R3 in the patent, element 2 |
| 5 | even asphere | -17.771 | 0.176 | air | R4 in the patent |
| 6 | even asphere | -13.897 | 0.619 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -1.918 | 0.062 | air | R6 in the patent |
| 8 | even asphere | 21.253 | 0.25 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 2.303 | 0.185 | air | R8 in the patent |
| 10 | even asphere | 4.965 | 0.535 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -56 | 0.378 | air | R10 in the patent |
| 12 | even asphere | -5.091 | 0.635 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -0.951 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 1.101 | 0.35 | 1.68 / 18.4 | R13 in the patent, element 7 |
| 15 | even asphere | 0.605 | 0.7 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.333 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.1741 | 1.1877E-03 | 4.8432E-02 | -2.0222E-01 | 7.9541E-01 | -1.9886E+00 | 3.3206E+00 | -3.6306E+00 |
| 5 | -1.5947 | -3.2568E-02 | 1.0718E-01 | -7.3976E-01 | 3.6267E+00 | -1.0668E+01 | 1.9529E+01 | -2.2204E+01 |
| 6 | 10 | -1.0658E-01 | -1.0540E-01 | 1.8299E-01 | -4.1671E-01 | -6.3662E-01 | 4.5725E+00 | -9.7748E+00 |
| 7 | 0.71559 | -4.3522E-03 | -2.4770E-01 | -1.0431E+00 | 6.9664E+00 | -1.7813E+01 | 2.5417E+01 | -2.1263E+01 |
| 8 | -10 | -1.3521E-01 | -1.2495E-02 | -1.4264E+00 | 5.2329E+00 | -9.0031E+00 | 8.4042E+00 | -4.0578E+00 |
| 9 | 0.91577 | -2.6485E-01 | 5.1853E-01 | -1.6863E+00 | 3.5136E+00 | -4.6142E+00 | 3.8804E+00 | -2.0089E+00 |
| 10 | -7.818 | -1.9511E-01 | 5.2385E-02 | 3.0658E-01 | -8.9508E-01 | 1.1169E+00 | -6.6925E-01 | 1.7850E-01 |
| 11 | -10 | -1.8791E-02 | -3.5724E-01 | 6.4438E-01 | -7.4322E-01 | 5.5900E-01 | -2.6712E-01 | 8.0376E-02 |
| 12 | 5.8119 | 3.0030E-01 | -5.2314E-01 | 5.6243E-01 | -4.2869E-01 | 2.6739E-01 | -1.2731E-01 | 4.0152E-02 |
| 13 | -5.4399 | -4.6756E-02 | 8.8667E-02 | -1.5714E-01 | 1.5212E-01 | -4.8942E-02 | -7.1846E-03 | 8.1040E-03 |
| 14 | -2.4182 | -2.9280E-01 | 2.3537E-01 | -2.7448E-01 | 2.7070E-01 | -1.7260E-01 | 6.8513E-02 | -1.6513E-02 |
| 15 | -3.5347 | -8.3725E-02 | -2.1529E-02 | 4.9335E-02 | -3.0994E-02 | 1.1055E-02 | -2.4721E-03 | 3.4368E-04 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 2.4198E+00 | -7.4381E-01 |
| 5 | 1.4589E+01 | -4.2245E+00 |
| 6 | 9.2965E+00 | -3.2085E+00 |
| 7 | 9.7349E+00 | -1.8714E+00 |
| 8 | 7.4792E-01 | 2.3086E-02 |
| 9 | 5.7724E-01 | -7.0139E-02 |
| 10 | -1.0169E-02 | -2.3914E-03 |
| 11 | -1.4844E-02 | 1.4461E-03 |
| 12 | -7.2767E-03 | 5.6867E-04 |
| 13 | -1.8172E-03 | 1.3674E-04 |
| 14 | 2.2170E-03 | -1.2701E-04 |
| 15 | -2.7305E-05 | 9.5221E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | 2.3216 | 0.76358 |
| x^4 y^0 | 1.3037E-01 | 1.5431E-01 |
| x^2 y^2 | 2.6169E-01 | 3.1130E-01 |
| x^0 y^4 | 1.3029E-01 | 1.5419E-01 |
| x^6 y^0 | -9.0381E-02 | 2.8405E-02 |
| x^4 y^2 | -2.7314E-01 | 7.8753E-02 |
| x^2 y^4 | -2.7223E-01 | 7.9864E-02 |
| x^0 y^6 | -9.0357E-02 | 2.6929E-02 |
| x^8 y^0 | 4.7398E-02 | -2.9320E-01 |
| x^6 y^2 | 1.9082E-01 | -1.1748E+00 |
| x^4 y^4 | 2.8573E-01 | -1.7645E+00 |
| x^2 y^6 | 1.9046E-01 | -1.1644E+00 |
| x^0 y^8 | 4.7524E-02 | -2.8602E-01 |
| x^10 y^0 | -1.7353E-02 | 5.2746E-01 |
| x^8 y^2 | -8.6917E-02 | 2.6426E+00 |
| x^6 y^4 | -1.7360E-01 | 5.3260E+00 |
| x^4 y^6 | -1.7376E-01 | 5.2853E+00 |
| x^2 y^8 | -8.7175E-02 | 2.6305E+00 |
| x^0 y^10 | -1.7463E-02 | 5.1865E-01 |
| x^12 y^0 | 3.9830E-03 | -4.8295E-01 |
| x^10 y^2 | 2.3832E-02 | -2.8728E+00 |
| x^8 y^4 | 5.9351E-02 | -7.3204E+00 |
| x^6 y^6 | 7.9213E-02 | -9.6911E+00 |
| x^4 y^8 | 5.9816E-02 | -7.2029E+00 |
| x^2 y^10 | 2.3842E-02 | -2.9137E+00 |
| x^0 y^12 | 3.9984E-03 | -4.8426E-01 |
| x^14 y^0 | -5.1868E-04 | 2.3408E-01 |
| x^12 y^2 | -3.6160E-03 | 1.6013E+00 |
| x^10 y^4 | -1.0793E-02 | 4.9256E+00 |
| x^8 y^6 | -1.7790E-02 | 8.2825E+00 |
| x^6 y^8 | -1.8198E-02 | 8.0756E+00 |
| x^4 y^10 | -1.0874E-02 | 4.8608E+00 |
| x^2 y^12 | -3.5205E-03 | 1.6721E+00 |
| x^0 y^14 | -5.0837E-04 | 2.4210E-01 |
| x^16 y^0 | 2.9103E-05 | -5.0295E-02 |
| x^14 y^2 | 2.3279E-04 | -3.8900E-01 |
| x^12 y^4 | 8.1538E-04 | -1.3898E+00 |
| x^10 y^6 | 1.5793E-03 | -2.8476E+00 |
| x^8 y^8 | 1.9973E-03 | -3.5221E+00 |
| x^6 y^10 | 1.6910E-03 | -2.7122E+00 |
| x^4 y^12 | 7.9003E-04 | -1.4014E+00 |
| x^2 y^14 | 2.0953E-04 | -4.1759E-01 |
| x^0 y^16 | 2.6396E-05 | -5.3827E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.817 | mm | 0.00727 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.34 | mm | 0.0267 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 3.28 | mm | 0.0262 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.001 | mm | 0.032 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.78 | mm | 0.0302 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 8.377 | mm | 0.067 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 2.03 | mm | 0.0162 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.75 | mm | 0.022 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.17) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (52.695, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.858, 46.8158) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.71 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.71.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.134 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element4` (calculated -3.819): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.555 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
