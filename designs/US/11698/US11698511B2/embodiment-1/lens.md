# Wide-angle lens with freeform surfaces, 7 elements, 1.77 mm, f/1.95

- lens: US11698511B2/embodiment-1
- source: US11698511B2
- example: Embodiment 1, tables 1, 2, 3
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 1.95
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd., from the patent "Camera optical lens". It has 7
elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.77 mm at f/1.95, with a half field of 60 degrees toward the corner of the image. The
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
- Entrance pupil diameter 0.908.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.105), (53.5, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.221 | 0.758 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | -5.223 | 0.145 | air | R2 in the patent |
| 3 | even asphere | 5.606 | 0.371 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 4 | even asphere | 2.885 | 0.563 | air | R4 in the patent |
| 5 | sphere | infinity | -0.066 | air | S1 in the patent, stop |
| 6 | even asphere | 2.706 | 0.842 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -1.863 | 0.218 | air | R6 in the patent |
| 8 | even asphere | 26.673 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 3.554 | 0.095 | air | R8 in the patent |
| 10 | even asphere | -11.095 | 0.59 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -28.43 | 0.125 | air | R10 in the patent |
| 12 | even asphere | 13.266 | 0.559 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -1.021 | 0.04 | air | R12 in the patent |
| 14 | XY polynomial | 1.082 | 0.366 | 1.6153 / 26 | R13 in the patent, element 7 |
| 15 | XY polynomial | 0.597 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.444 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -21.947 | 1.0096E-01 | -6.3175E-02 | 2.8349E-02 | -8.6410E-03 | 1.7615E-03 | -2.2748E-04 | 1.6665E-05 |
| 2 | -5.6392 | 1.0248E+00 | -2.3851E+00 | 5.9953E+00 | -1.2247E+01 | 1.7395E+01 | -1.6109E+01 | 9.2093E+00 |
| 3 | 8.135 | 7.8730E-01 | -2.6919E+00 | 9.3712E+00 | -2.4831E+01 | 4.5591E+01 | -5.5068E+01 | 4.1447E+01 |
| 4 | 0.14173 | 3.2867E-01 | -1.0141E+00 | 5.6516E+00 | -2.1091E+01 | 5.7046E+01 | -1.0595E+02 | 1.2729E+02 |
| 6 | -6.6541 | 7.0308E-02 | 3.2363E-02 | -4.0547E-01 | 1.1082E+00 | -1.7094E+00 | 8.9554E-01 | 0 |
| 7 | 1.9269 | -9.0410E-02 | 1.7818E-01 | -9.0910E-02 | -8.6100E-01 | 3.2631E+00 | -6.9143E+00 | 9.1357E+00 |
| 8 | -10 | -4.4691E-01 | 5.3897E-01 | -6.0681E-01 | -6.6423E-01 | 3.8038E+00 | -6.6527E+00 | 5.0837E+00 |
| 9 | -7.8886 | -2.9830E-01 | 2.9928E-01 | 2.5876E-01 | -1.5809E+00 | 2.6800E+00 | -2.3992E+00 | 1.1930E+00 |
| 10 | -7.3053 | 1.3867E-02 | -3.7746E-01 | 1.6735E+00 | -3.6296E+00 | 4.4342E+00 | -3.0925E+00 | 1.1572E+00 |
| 11 | 10 | 9.9757E-02 | -1.0501E+00 | 2.2001E+00 | -3.0095E+00 | 2.6870E+00 | -1.4710E+00 | 4.2668E-01 |
| 12 | 10 | 4.2499E-01 | -1.3713E+00 | 2.3690E+00 | -2.7214E+00 | 2.1110E+00 | -1.0860E+00 | 3.4482E-01 |
| 13 | -0.73148 | 5.1522E-01 | -7.6846E-01 | 1.0145E+00 | -7.5369E-01 | 3.2130E-01 | -9.0465E-02 | 2.1452E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -5.2242E-07 | 0 |
| 2 | -2.9155E+00 | 3.8536E-01 |
| 3 | -1.7472E+01 | 3.1199E+00 |
| 4 | -8.7235E+01 | 2.5384E+01 |
| 6 | 0 | 0 |
| 7 | -6.7291E+00 | 2.0308E+00 |
| 8 | -1.1121E+00 | -2.4006E-01 |
| 9 | -2.9900E-01 | 2.7262E-02 |
| 10 | -1.8120E-01 | 0 |
| 11 | -3.4803E-02 | -6.2756E-03 |
| 12 | -5.9234E-02 | 4.0801E-03 |
| 13 | -4.2340E-03 | 4.1920E-04 |

| term | surface 14 | surface 15 |
|---|---|---|
| K | -2.1559 | -2.9115 |
| x^4 y^0 | -3.7830E-01 | -2.7343E-01 |
| x^2 y^2 | -7.5768E-01 | -5.4780E-01 |
| x^0 y^4 | -3.7812E-01 | -2.7310E-01 |
| x^6 y^0 | -9.7041E-03 | 2.3618E-01 |
| x^4 y^2 | -2.8251E-02 | 7.0929E-01 |
| x^2 y^4 | -2.8041E-02 | 7.0823E-01 |
| x^0 y^6 | -9.3305E-03 | 2.3662E-01 |
| x^8 y^0 | 4.7467E-01 | -1.3322E-01 |
| x^6 y^2 | 1.8991E+00 | -5.3315E-01 |
| x^4 y^4 | 2.8482E+00 | -7.9872E-01 |
| x^2 y^6 | 1.8974E+00 | -5.3281E-01 |
| x^0 y^8 | 4.7406E-01 | -1.3397E-01 |
| x^10 y^0 | -5.7753E-01 | 4.9827E-02 |
| x^8 y^2 | -2.8883E+00 | 2.4919E-01 |
| x^6 y^4 | -5.7750E+00 | 4.9855E-01 |
| x^4 y^6 | -5.7753E+00 | 4.9778E-01 |
| x^2 y^8 | -2.8879E+00 | 2.4928E-01 |
| x^0 y^10 | -5.7753E-01 | 4.9951E-02 |
| x^12 y^0 | 3.6887E-01 | -1.2251E-02 |
| x^10 y^2 | 2.2134E+00 | -7.3528E-02 |
| x^8 y^4 | 5.5328E+00 | -1.8388E-01 |
| x^6 y^6 | 7.3776E+00 | -2.4505E-01 |
| x^4 y^8 | 5.5325E+00 | -1.8387E-01 |
| x^2 y^10 | 2.2146E+00 | -7.3438E-02 |
| x^0 y^12 | 3.6894E-01 | -1.2127E-02 |
| x^14 y^0 | -1.4281E-01 | 1.8929E-03 |
| x^12 y^2 | -9.9970E-01 | 1.3251E-02 |
| x^10 y^4 | -2.9992E+00 | 3.9726E-02 |
| x^8 y^6 | -4.9987E+00 | 6.6223E-02 |
| x^6 y^8 | -4.9988E+00 | 6.6210E-02 |
| x^4 y^10 | -2.9989E+00 | 3.9806E-02 |
| x^2 y^12 | -9.9974E-01 | 1.3253E-02 |
| x^0 y^14 | -1.4275E-01 | 1.8491E-03 |
| x^16 y^0 | 3.3493E-02 | -1.6688E-04 |
| x^14 y^2 | 2.6794E-01 | -1.3329E-03 |
| x^12 y^4 | 9.3790E-01 | -4.6652E-03 |
| x^10 y^6 | 1.8757E+00 | -9.3192E-03 |
| x^8 y^8 | 2.3444E+00 | -1.1670E-02 |
| x^6 y^10 | 1.8759E+00 | -9.3255E-03 |
| x^4 y^12 | 9.3781E-01 | -4.6550E-03 |
| x^2 y^14 | 2.6770E-01 | -1.3553E-03 |
| x^0 y^16 | 3.3507E-02 | -1.6351E-04 |
| x^18 y^0 | -4.3728E-03 | 6.5572E-06 |
| x^16 y^2 | -3.9355E-02 | 5.8901E-05 |
| x^14 y^4 | -1.5741E-01 | 2.3667E-04 |
| x^12 y^6 | -3.6725E-01 | 5.5632E-04 |
| x^10 y^8 | -5.5076E-01 | 8.3138E-04 |
| x^8 y^10 | -5.5076E-01 | 8.2541E-04 |
| x^6 y^12 | -3.6740E-01 | 5.5572E-04 |
| x^4 y^14 | -1.5743E-01 | 2.3274E-04 |
| x^2 y^16 | -3.9517E-02 | 4.6600E-05 |
| x^0 y^18 | -4.4029E-03 | 6.1335E-06 |
| x^20 y^0 | 2.4360E-04 | -2.3082E-08 |
| x^18 y^2 | 2.4362E-03 | -2.6374E-07 |
| x^16 y^4 | 1.0955E-02 | -1.2394E-06 |
| x^14 y^6 | 2.9212E-02 | -4.3415E-06 |
| x^12 y^8 | 5.1105E-02 | -7.0524E-06 |
| x^10 y^10 | 6.1295E-02 | -7.2248E-06 |
| x^8 y^12 | 5.1147E-02 | -6.0998E-06 |
| x^6 y^14 | 2.9212E-02 | -4.2076E-06 |
| x^4 y^16 | 1.0991E-02 | -1.8370E-06 |
| x^2 y^18 | 2.5244E-03 | 5.1251E-06 |
| x^0 y^20 | 2.4885E-04 | 4.6849E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -7.766 | mm | 0.0621 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -9.165 | mm | 0.0733 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.161 | mm | 0.0173 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -5.998 | mm | 0.048 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -33.723 | mm | 0.27 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.76 | mm | 0.0141 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -3.022 | mm | 0.0242 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.105) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.5, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.1 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.1.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.066 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -9.252), `f_element4` (calculated -6.055): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
