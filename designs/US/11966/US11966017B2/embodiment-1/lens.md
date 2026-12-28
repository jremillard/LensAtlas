# Wide-angle lens with freeform surfaces, 7 elements, 1.716 mm, f/1.85

- lens: US11966017B2/embodiment-1
- source: US11966017B2
- example: Embodiment 1, tables 1, 2, 3
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.716
- f_number: 1.85
- half_field_deg: 60.45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
7 elements with 2 freeform surfaces (XY polynomials up to order 16) and 12 even aspheres. The focal
length is 1.716 mm at f/1.85, with a half field of 60.45 degrees toward the corner of the image. The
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
- Stop: surface 3.
- Entrance pupil diameter 0.927.
- Fields, field angle in deg as (x, y): (0, 0), (0, 46.44), (54.295, 0), (54.6765, 46.6235).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -8.763 | 0.431 | 1.545 / 56 | R1 in the patent, element 1 |
| 2 | even asphere | 2.141 | 1.721 | air | R2 in the patent |
| 3 | sphere | infinity | -0.151 | air | S1 in the patent, stop |
| 4 | even asphere | 1.97 | 0.446 | 1.545 / 56 | R3 in the patent, element 2 |
| 5 | even asphere | -7.686 | 0.134 | air | R4 in the patent |
| 6 | even asphere | -440.844 | 0.598 | 1.545 / 56 | R5 in the patent, element 3 |
| 7 | even asphere | -2.753 | 0.301 | air | R6 in the patent |
| 8 | even asphere | -44.102 | 0.25 | 1.661 / 20.53 | R7 in the patent, element 4 |
| 9 | even asphere | 2.532 | 0.075 | air | R8 in the patent |
| 10 | even asphere | 9.962 | 0.546 | 1.545 / 56 | R9 in the patent, element 5 |
| 11 | even asphere | -4.712 | 0.212 | air | R10 in the patent |
| 12 | even asphere | -6.17 | 0.642 | 1.545 / 56 | R11 in the patent, element 6 |
| 13 | even asphere | -0.91 | 0.04 | air | R12 in the patent |
| 14 | XY polynomial | 1.223 | 0.35 | 1.6449 / 22.54 | R13 in the patent, element 7 |
| 15 | XY polynomial | 0.58 | 0.7 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.205 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10 | 1.7139E-01 | -1.1762E-01 | 6.0951E-02 | -2.3043E-02 | 5.9285E-03 | -9.8228E-04 | 9.4520E-05 |
| 2 | 1.1723 | 2.0618E-01 | 3.8121E-02 | -2.9519E-01 | 4.6078E-01 | -3.7763E-01 | 1.7712E-01 | -4.7046E-02 |
| 4 | 0.88249 | 1.5180E-02 | 1.3245E-02 | -2.0679E-03 | 0 | 0 | 0 | 0 |
| 5 | -10 | 4.5719E-02 | -1.1086E-02 | -2.5785E-02 | 2.3998E-02 | 0 | 0 | 0 |
| 6 | 10 | -4.2585E-02 | -1.3029E-01 | 5.1606E-02 | -2.0282E-01 | 8.9802E-02 | 0 | 0 |
| 7 | 3.6383 | -1.7318E-01 | 2.5392E-02 | 3.7683E-03 | -3.0594E-02 | 9.6083E-03 | 0 | 0 |
| 8 | 5 | -5.1173E-01 | 4.2993E-01 | -7.9952E-01 | 1.9398E+00 | -2.5922E+00 | 1.7598E+00 | -5.1071E-01 |
| 9 | 1.4572 | -3.5765E-01 | 4.2919E-01 | -3.1287E-01 | 8.4065E-02 | 4.2853E-02 | -3.2508E-02 | 3.9269E-03 |
| 10 | 10 | 3.9474E-03 | -3.1737E-02 | 2.0851E-01 | -3.8764E-01 | 2.9311E-01 | -9.0746E-02 | 7.7130E-03 |
| 11 | -9.9301 | 2.2305E-01 | -8.5167E-01 | 1.6500E+00 | -2.4274E+00 | 2.6935E+00 | -2.0724E+00 | 1.0060E+00 |
| 12 | 9.9966 | 5.4178E-01 | -1.1598E+00 | 1.6779E+00 | -1.7641E+00 | 1.2783E+00 | -6.1662E-01 | 1.9166E-01 |
| 13 | -6.2865 | 7.6522E-02 | -9.3793E-02 | -3.3626E-02 | 2.7094E-01 | -4.0524E-01 | 3.0157E-01 | -1.2000E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.0101E-06 | 0 |
| 2 | 5.3184E-03 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -2.7232E-01 | 3.1148E-02 |
| 12 | -3.5094E-02 | 2.8679E-03 |
| 13 | 2.4343E-02 | -1.9820E-03 |

| term | surface 14 | surface 15 |
|---|---|---|
| K | -3.4905 | -4.0081 |
| x^4 y^0 | -2.4590E-01 | -9.7910E-02 |
| x^2 y^2 | -4.8916E-01 | -1.9644E-01 |
| x^0 y^4 | -2.4393E-01 | -9.3989E-02 |
| x^6 y^0 | 1.2875E-01 | 2.5457E-02 |
| x^4 y^2 | 3.7690E-01 | 7.8863E-02 |
| x^2 y^4 | 3.7818E-01 | 7.7196E-02 |
| x^0 y^6 | 1.2728E-01 | 1.9850E-02 |
| x^8 y^0 | -7.4567E-02 | -1.9434E-03 |
| x^6 y^2 | -2.8543E-01 | -8.9938E-03 |
| x^4 y^4 | -4.2351E-01 | -9.5365E-03 |
| x^2 y^6 | -2.9516E-01 | -1.1868E-02 |
| x^0 y^8 | -7.5649E-02 | 1.3373E-03 |
| x^10 y^0 | 4.0352E-02 | -2.9772E-04 |
| x^8 y^2 | 1.9439E-01 | -1.3502E-03 |
| x^6 y^4 | 3.8947E-01 | -5.1997E-03 |
| x^4 y^6 | 3.8804E-01 | -2.8468E-03 |
| x^2 y^8 | 2.0233E-01 | -3.2621E-04 |
| x^0 y^10 | 4.2157E-02 | -4.6037E-05 |
| x^12 y^0 | -1.2937E-02 | 5.6622E-05 |
| x^10 y^2 | -7.7070E-02 | 3.2839E-04 |
| x^8 y^4 | -1.9697E-01 | 1.5269E-03 |
| x^6 y^6 | -2.6166E-01 | 1.4059E-03 |
| x^4 y^8 | -1.9104E-01 | 8.4177E-04 |
| x^2 y^10 | -7.7916E-02 | 5.8785E-04 |
| x^0 y^12 | -1.3591E-02 | -9.4221E-04 |
| x^14 y^0 | 1.9822E-03 | -6.6441E-06 |
| x^12 y^2 | 1.4807E-02 | -2.5053E-05 |
| x^10 y^4 | 4.6806E-02 | -1.2672E-04 |
| x^8 y^6 | 7.7738E-02 | -9.4816E-05 |
| x^6 y^8 | 7.7087E-02 | -1.3608E-04 |
| x^4 y^10 | 4.2422E-02 | -1.9707E-04 |
| x^2 y^12 | 1.3345E-02 | -1.0804E-04 |
| x^0 y^14 | 1.9400E-03 | 2.9726E-04 |
| x^16 y^0 | -1.0501E-04 | 7.3615E-07 |
| x^14 y^2 | -1.0796E-03 | 1.1810E-06 |
| x^12 y^4 | -4.1878E-03 | 3.7947E-07 |
| x^10 y^6 | -8.2329E-03 | -7.8630E-06 |
| x^8 y^8 | -1.0227E-02 | 2.2139E-05 |
| x^6 y^10 | -8.3908E-03 | -2.5069E-05 |
| x^4 y^12 | -3.0760E-03 | 2.8726E-05 |
| x^2 y^14 | -5.4278E-04 | 1.5639E-05 |
| x^0 y^16 | -8.2578E-05 | -2.5412E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.716 | mm | 0.00686 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.1 | mm | 0.051 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 2.92 | mm | 0.0234 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 5.064 | mm | 0.0405 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -3.58 | mm | 0.0286 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 5.929 | mm | 0.0474 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.871 | mm | 0.015 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.161 | mm | 0.0173 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 46.44) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (54.295, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.6765, 46.6235) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.71 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.71.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.151 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element4` (calculated -3.615): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.555 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
