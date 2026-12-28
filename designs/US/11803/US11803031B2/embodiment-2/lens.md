# Miniature camera lens with freeform surfaces, 5 elements, 5.8 mm, f/2.4

- lens: US11803031B2/embodiment-2
- source: US11803031B2
- example: Embodiment 2, tables 4, 5, 6
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 2.4
- half_field_deg: 22.805
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 5.8 mm at f/2.4, with a half field of 22.805 degrees toward the corner of the image.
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
- Stop: surface 1.
- Entrance pupil diameter 2.417.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.365), (18.725, 0), (18.5915, 14.159).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.434 | air | S1 in the patent, stop |
| 2 | even asphere | 1.809 | 0.934 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 3 | even asphere | -11.928 | 0.341 | air | R2 in the patent |
| 4 | even asphere | -5.94 | 0.249 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 3.128 | 0.488 | air | R4 in the patent |
| 6 | even asphere | 6.698 | 0.483 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -13.507 | 0.832 | air | R6 in the patent |
| 8 | even asphere | 6.089 | 0.37 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | 3.701 | 0.826 | air | R8 in the patent |
| 10 | XY polynomial | -3.801 | 0.58 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | XY polynomial | -20.647 | 0.237 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.203 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0079633 | -1.8891E-03 | 2.8900E-03 | -4.7702E-03 | 4.7176E-03 | -1.2780E-03 | -5.2598E-04 | 2.1332E-04 |
| 3 | 89.006 | 3.6307E-02 | -6.5704E-03 | 9.4633E-03 | -3.4328E-03 | -2.0329E-03 | -9.0258E-04 | 1.5610E-03 |
| 4 | 23.333 | 7.6497E-02 | 8.6184E-03 | -2.5772E-02 | -2.6080E-03 | 9.2813E-03 | 1.8006E-03 | 4.2895E-04 |
| 5 | 3.8428 | 9.1134E-03 | 7.5201E-02 | -6.3859E-02 | -5.0831E-03 | 2.2621E-02 | 6.7323E-03 | -5.5014E-03 |
| 6 | -120.75 | -3.7767E-02 | 2.6970E-02 | 7.5675E-03 | 3.9698E-03 | -5.4665E-03 | -2.1949E-03 | 2.0710E-03 |
| 7 | 73.163 | -8.1898E-02 | 5.5388E-02 | -1.3970E-02 | 3.6869E-03 | 2.6272E-03 | -2.3565E-03 | 9.4911E-04 |
| 8 | 15.767 | -1.8183E-01 | 2.0070E-02 | 6.5006E-03 | -5.3559E-03 | 3.9681E-03 | -1.9225E-03 | 2.1167E-04 |
| 9 | 2.4647 | -1.2475E-01 | 2.5575E-02 | 1.6946E-03 | -7.6580E-04 | -6.2534E-04 | 2.4304E-04 | -5.3405E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 6.5635E-05 | -2.9664E-05 |
| 3 | 9.4334E-04 | -6.2586E-04 |
| 4 | -7.6969E-04 | -3.1255E-04 |
| 5 | -1.7634E-03 | -3.3195E-04 |
| 6 | 1.0056E-03 | -8.1235E-04 |
| 7 | -2.9626E-04 | -6.4316E-05 |
| 8 | -7.6009E-05 | 8.1879E-06 |
| 9 | 2.1063E-05 | -4.1486E-06 |

| term | surface 10 | surface 11 |
|---|---|---|
| K | 0.21058 | -881 |
| x^4 y^0 | -8.3934E-04 | -5.0228E-02 |
| x^2 y^2 | -1.6329E-03 | -1.0174E-01 |
| x^0 y^4 | -2.3708E-04 | -4.9252E-02 |
| x^6 y^0 | 7.5947E-03 | 1.4524E-02 |
| x^4 y^2 | 2.2456E-02 | 4.3860E-02 |
| x^2 y^4 | 2.2675E-02 | 4.4019E-02 |
| x^0 y^6 | 8.2660E-03 | 1.5275E-02 |
| x^8 y^0 | -1.5724E-03 | -2.5540E-03 |
| x^6 y^2 | -6.3431E-03 | -1.0148E-02 |
| x^4 y^4 | -9.4995E-03 | -1.5226E-02 |
| x^2 y^6 | -6.2042E-03 | -1.0063E-02 |
| x^0 y^8 | -1.6020E-03 | -2.5246E-03 |
| x^10 y^0 | -1.9127E-04 | 6.9886E-05 |
| x^8 y^2 | -9.7617E-04 | 3.5128E-04 |
| x^6 y^4 | -1.9554E-03 | 6.9958E-04 |
| x^4 y^6 | -1.9295E-03 | 7.0857E-04 |
| x^2 y^8 | -9.1700E-04 | 3.7680E-04 |
| x^0 y^10 | -2.2338E-04 | 5.6395E-05 |
| x^12 y^0 | 6.2548E-05 | 7.0525E-06 |
| x^10 y^2 | 3.6713E-04 | 3.1445E-05 |
| x^8 y^4 | 9.1603E-04 | 7.5208E-05 |
| x^6 y^6 | 1.2280E-03 | 1.0246E-04 |
| x^4 y^8 | 9.2928E-04 | 8.0906E-05 |
| x^2 y^10 | 5.3366E-04 | 4.7225E-05 |
| x^0 y^12 | 5.4705E-05 | 1.8910E-06 |
| x^14 y^0 | 1.9376E-05 | -8.2510E-07 |
| x^12 y^2 | 1.3266E-04 | -1.1249E-05 |
| x^10 y^4 | 3.9594E-04 | -3.4760E-05 |
| x^8 y^6 | 6.6238E-04 | -5.9465E-05 |
| x^6 y^8 | 6.6427E-04 | -5.7308E-05 |
| x^4 y^10 | 4.0194E-04 | -2.9118E-05 |
| x^2 y^12 | 2.0910E-04 | -4.7514E-06 |
| x^0 y^14 | 1.6401E-05 | -2.5552E-06 |
| x^16 y^0 | -4.2276E-06 | 1.0333E-06 |
| x^14 y^2 | -3.3922E-05 | 7.3752E-06 |
| x^12 y^4 | -1.2013E-04 | 2.5698E-05 |
| x^10 y^6 | -2.3942E-04 | 5.0452E-05 |
| x^8 y^8 | -2.9843E-04 | 6.3481E-05 |
| x^6 y^10 | -2.3865E-04 | 5.2457E-05 |
| x^4 y^12 | -1.1878E-04 | 2.7459E-05 |
| x^2 y^14 | -2.6995E-05 | 9.6439E-06 |
| x^0 y^16 | -5.3312E-06 | 7.6611E-07 |
| x^18 y^0 | 5.1553E-07 | 1.1070E-08 |
| x^16 y^2 | 4.8843E-06 | 1.1425E-07 |
| x^14 y^4 | 1.8749E-05 | 5.4197E-07 |
| x^12 y^6 | 4.4027E-05 | 1.0207E-06 |
| x^10 y^8 | 6.6596E-05 | 1.3862E-06 |
| x^8 y^10 | 6.6230E-05 | 1.8184E-06 |
| x^6 y^12 | 4.3213E-05 | 1.9891E-06 |
| x^4 y^14 | 1.5368E-05 | 1.8235E-06 |
| x^2 y^16 | 2.6314E-06 | 1.4983E-06 |
| x^0 y^18 | 2.7948E-07 | 1.9923E-08 |
| x^20 y^0 | -9.0839E-08 | -2.4955E-08 |
| x^18 y^2 | -8.5382E-07 | -1.1595E-07 |
| x^16 y^4 | -4.2744E-06 | -4.3207E-07 |
| x^14 y^6 | -1.1292E-05 | -1.2427E-06 |
| x^12 y^8 | -1.9474E-05 | -2.2894E-06 |
| x^10 y^10 | -2.3424E-05 | -2.6434E-06 |
| x^8 y^12 | -1.9843E-05 | -1.8104E-06 |
| x^6 y^14 | -1.2257E-05 | 1.4789E-06 |
| x^4 y^16 | -7.2066E-06 | -1.2017E-06 |
| x^2 y^18 | 2.6396E-06 | 1.3496E-06 |
| x^0 y^20 | 6.6767E-08 | 8.9580E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 2.944 | mm | 0.0236 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -3.032 | mm | 0.0243 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 6.762 | mm | 0.0541 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -18.256 | mm | 0.146 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.625 | mm | 0.069 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 14.365) deg | 1.5 | mm | 0.03 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (18.725, 0) deg | 2 | mm | 0.04 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (18.5915, 14.159) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.753 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.753.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.434 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -3.066), `f_element3` (calculated 6.839): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source. What it found is corrected here: the missing
  focal length of element 1.
