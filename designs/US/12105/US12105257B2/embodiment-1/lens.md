# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US12105257B2/embodiment-1
- source: US12105257B2
- example: Embodiment 1, tables 1, 2, 3
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal
length is 1.8 mm at f/1.8, with a half field of 60 degrees toward the corner of the image. The free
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
- Entrance pupil diameter 1.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.54), (53.675, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.706 | 0.557 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | 8.028 | 0.731 | air | R2 in the patent |
| 3 | even asphere | 2.307 | 0.322 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 3.428 | 0.352 | air | R4 in the patent |
| 5 | sphere | infinity | -0.053 | air | S1 in the patent, stop |
| 6 | even asphere | 3.017 | 0.412 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | 6.735 | 0.05 | air | R6 in the patent |
| 8 | even asphere | 4.312 | 0.569 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.85 | 0.16 | air | R8 in the patent |
| 10 | even asphere | -8.639 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 7.764 | 0.152 | air | R10 in the patent |
| 12 | even asphere | -4.388 | 0.565 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 7.609 | 0.078 | air | R12 in the patent |
| 14 | even asphere | 3.19 | 0.537 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.023 | 0.04 | air | R14 in the patent |
| 16 | even asphere | 1.63 | 0.449 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | even asphere | 0.656 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.23 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.54686 | 7.0376E-02 | 2.1279E-01 | -1.0676E+00 | 3.9962E+00 | -8.4982E+00 | 1.0459E+01 | -6.8893E+00 |
| 4 | 8.0542 | 1.3177E-01 | -4.8657E-02 | 1.0519E+00 | -3.0411E+00 | 5.1511E+00 | -3.4654E+00 | 0 |
| 6 | -2.5438 | 2.7879E-02 | 7.7464E-02 | -1.9702E-01 | 4.7072E-01 | -4.6774E-01 | 0 | 0 |
| 7 | 10 | -2.4001E-01 | -9.0940E-02 | 1.7898E-01 | -1.3558E-01 | 1.1205E+00 | -1.2065E+00 | 0 |
| 8 | -9.8626 | -1.7997E-01 | -1.4558E-01 | -1.5623E-01 | 8.0853E-01 | -4.8162E-01 | 2.0262E-01 | -1.9178E-01 |
| 9 | 1.0388 | -1.0732E-01 | -1.2083E-01 | 4.6083E-01 | -1.6701E+00 | 3.8440E+00 | -4.4884E+00 | 2.3002E+00 |
| 10 | -10 | -3.6273E-01 | -7.0182E-02 | 1.1759E-01 | -1.3716E+00 | 6.4462E+00 | -1.0904E+01 | 8.0550E+00 |
| 11 | 10 | -1.8584E-01 | 8.4551E-02 | -1.4315E-01 | 9.5290E-03 | 5.9699E-01 | -8.2430E-01 | 4.3111E-01 |
| 12 | -4.235 | -7.3499E-02 | 1.2545E-01 | 3.0401E-01 | -1.6465E+00 | 2.7104E+00 | -2.1204E+00 | 8.1430E-01 |
| 13 | 3.4895 | -1.4095E-01 | -6.7513E-01 | 1.1114E+00 | -8.3230E-01 | 3.2713E-01 | -5.8723E-02 | 4.0310E-03 |
| 14 | 2.1941 | 2.4068E-01 | -6.6271E-01 | 8.9981E-01 | -6.4658E-01 | 6.5149E-02 | 2.1842E-01 | -1.5208E-01 |
| 15 | -0.68955 | 6.5453E-01 | -5.8079E-01 | 1.0979E+00 | -1.6190E+00 | 1.3488E+00 | -6.6161E-01 | 1.9182E-01 |
| 16 | -1.349 | -3.2312E-01 | -3.5983E-02 | 3.3460E-01 | -3.3186E-01 | 1.6038E-01 | -4.1465E-02 | 5.2458E-03 |
| 17 | -3.4488 | -2.0970E-01 | 1.6431E-01 | -9.1768E-02 | 3.4856E-02 | -8.8073E-03 | 1.4429E-03 | -1.4627E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 1.8218E+00 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -2.4168E-01 | 0 |
| 10 | -2.2197E+00 | 0 |
| 11 | -8.2045E-02 | 0 |
| 12 | -1.2441E-01 | 0 |
| 13 | -1.2299E-03 | 3.7079E-04 |
| 14 | 4.2027E-02 | -4.3358E-03 |
| 15 | -3.0484E-02 | 2.0513E-03 |
| 16 | -1.8741E-04 | -1.1490E-05 |
| 17 | 8.2427E-06 | -1.9362E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -25 | 9.9981 |
| x^4 y^0 | 9.1129E-02 | 2.6922E-01 |
| x^2 y^2 | 1.8234E-01 | 5.3887E-01 |
| x^0 y^4 | 9.1181E-02 | 2.6963E-01 |
| x^6 y^0 | -4.8837E-02 | -1.8591E-01 |
| x^4 y^2 | -1.4654E-01 | -5.5613E-01 |
| x^2 y^4 | -1.4651E-01 | -5.5899E-01 |
| x^0 y^6 | -4.8899E-02 | -1.8673E-01 |
| x^8 y^0 | 2.2442E-02 | 1.7160E-01 |
| x^6 y^2 | 8.9764E-02 | 6.8586E-01 |
| x^4 y^4 | 1.3466E-01 | 1.0228E+00 |
| x^2 y^6 | 8.9753E-02 | 6.9090E-01 |
| x^0 y^8 | 2.2464E-02 | 1.7221E-01 |
| x^10 y^0 | -7.7308E-03 | -1.0016E-01 |
| x^8 y^2 | -3.8660E-02 | -5.0957E-01 |
| x^6 y^4 | -7.7319E-02 | -9.9352E-01 |
| x^4 y^6 | -7.7318E-02 | -1.0024E+00 |
| x^2 y^8 | -3.8643E-02 | -5.0541E-01 |
| x^0 y^10 | -7.7290E-03 | -1.0075E-01 |
| x^12 y^0 | 1.8910E-03 | 3.7678E-02 |
| x^10 y^2 | 1.1348E-02 | 2.3691E-01 |
| x^8 y^4 | 2.8370E-02 | 5.7021E-01 |
| x^6 y^6 | 3.7816E-02 | 7.5395E-01 |
| x^4 y^8 | 2.8378E-02 | 5.7545E-01 |
| x^2 y^10 | 1.1336E-02 | 2.2575E-01 |
| x^0 y^12 | 1.8895E-03 | 3.8474E-02 |
| x^14 y^0 | -3.1554E-04 | -6.7498E-03 |
| x^12 y^2 | -2.2084E-03 | -5.0852E-02 |
| x^10 y^4 | -6.6247E-03 | -1.4651E-01 |
| x^8 y^6 | -1.1042E-02 | -2.3960E-01 |
| x^6 y^8 | -1.1041E-02 | -2.4161E-01 |
| x^4 y^10 | -6.6283E-03 | -1.4581E-01 |
| x^2 y^12 | -2.2094E-03 | -4.6124E-02 |
| x^0 y^14 | -3.1550E-04 | -7.1024E-03 |
| x^16 y^0 | 3.4035E-05 | 0 |
| x^14 y^2 | 2.7224E-04 | 0 |
| x^12 y^4 | 9.5269E-04 | 0 |
| x^10 y^6 | 1.9058E-03 | 0 |
| x^8 y^8 | 2.3820E-03 | 0 |
| x^6 y^10 | 1.9055E-03 | 0 |
| x^4 y^12 | 9.5318E-04 | 0 |
| x^2 y^14 | 2.7315E-04 | 0 |
| x^0 y^16 | 3.4021E-05 | 0 |
| x^18 y^0 | -2.1324E-06 | 0 |
| x^16 y^2 | -1.9210E-05 | 0 |
| x^14 y^4 | -7.6873E-05 | 0 |
| x^12 y^6 | -1.7930E-04 | 0 |
| x^10 y^8 | -2.6882E-04 | 0 |
| x^8 y^10 | -2.6906E-04 | 0 |
| x^6 y^12 | -1.7918E-04 | 0 |
| x^4 y^14 | -7.6628E-05 | 0 |
| x^2 y^16 | -1.9044E-05 | 0 |
| x^0 y^18 | -2.1361E-06 | 0 |
| x^20 y^0 | 5.8897E-08 | 0 |
| x^18 y^2 | 5.9074E-07 | 0 |
| x^16 y^4 | 2.6605E-06 | 0 |
| x^14 y^6 | 7.1167E-06 | 0 |
| x^12 y^8 | 1.2381E-05 | 0 |
| x^10 y^10 | 1.4832E-05 | 0 |
| x^8 y^12 | 1.2562E-05 | 0 |
| x^6 y^14 | 6.9774E-06 | 0 |
| x^4 y^16 | 2.6064E-06 | 0 |
| x^2 y^18 | 5.3840E-07 | 0 |
| x^0 y^20 | 6.1816E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.639 | mm | 0.0291 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 9.488 | mm | 0.0759 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 9.631 | mm | 0.077 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 2.45 | mm | 0.0196 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.92 | mm | 0.0474 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -5.012 | mm | 0.0401 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.486 | mm | 0.0119 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.19 | mm | 0.0175 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.54) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.675, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.201 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.201.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.053 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 9.578), `f_element5` (calculated -5.978): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
