# Wide-angle lens with freeform surfaces, 7 elements, 1.337 mm, f/2

- lens: US11662554B2/embodiment-4
- source: US11662554B2
- example: Embodiment 4, tables 10, 11, 12
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.337
- f_number: 2
- half_field_deg: 60.215
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd., from the patent "Camera optical lens". It has 7
elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.337 mm at f/2, with a half field of 60.215 degrees toward the corner of the image. The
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
- Entrance pupil diameter 0.669.
- Fields, field angle in deg as (x, y): (0, 0), (0, 49.495), (55.225, 0), (54.4183, 46.3507).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -3.186 | 0.24 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 1.475 | 0.15 | air | R2 in the patent |
| 3 | XY polynomial | 1.494 | 0.323 | 1.64 / 23.54 | R3 in the patent, element 2 |
| 4 | XY polynomial | 3.651 | 0.236 | air | R4 in the patent |
| 5 | sphere | infinity | 0.052 | air | S1 in the patent, stop |
| 6 | even asphere | 2.068 | 0.549 | 1.545 / 55.81 | R5 in the patent, element 3 |
| 7 | even asphere | -1.578 | 0.166 | air | R6 in the patent |
| 8 | even asphere | -8.148 | 0.222 | 1.6613 / 20.37 | R7 in the patent, element 4 |
| 9 | even asphere | 2.128 | 0.051 | air | R8 in the patent |
| 10 | even asphere | -4.171 | 0.417 | 1.545 / 55.81 | R9 in the patent, element 5 |
| 11 | even asphere | -1.241 | 0.05 | air | R10 in the patent |
| 12 | even asphere | -3.286 | 0.501 | 1.545 / 55.81 | R11 in the patent, element 6 |
| 13 | even asphere | -0.842 | 0.049 | air | R12 in the patent |
| 14 | even asphere | 3.015 | 0.735 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | 0.946 | 0.303 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.269 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -202.79 | 3.3868E-01 | -4.8766E-01 | 4.7969E-01 | -3.2925E-01 | 1.4862E-01 | -3.8455E-02 | 4.1389E-03 |
| 2 | 0.58971 | 7.2530E-01 | -1.1181E+00 | 2.4629E-01 | 1.9670E+00 | -5.1522E+00 | 4.3442E+00 | -1.1103E+00 |
| 6 | 3.051 | 1.0294E-01 | -2.2870E-01 | -2.7078E-02 | 1.0358E+00 | 6.3620E-01 | -1.2384E+01 | 1.0351E+01 |
| 7 | 2.8717 | -3.5721E-01 | 1.0721E-01 | -8.8027E-02 | 4.8995E-01 | 1.5804E+00 | 2.8885E+00 | -3.1890E+00 |
| 8 | 105.27 | -1.6902E+00 | 3.4654E+00 | -1.9859E+01 | 1.0914E+02 | -4.2271E+02 | 1.0993E+03 | -1.6852E+03 |
| 9 | -35.464 | -9.4749E-01 | 3.1917E+00 | -1.2344E+01 | 3.2852E+01 | -5.6724E+01 | 6.8416E+01 | -5.6579E+01 |
| 10 | -986.37 | -3.4687E-01 | 2.5642E+00 | -1.1597E+01 | 3.2683E+01 | -5.8675E+01 | 6.8716E+01 | -5.1751E+01 |
| 11 | -9.0046 | -1.2349E-01 | 6.2495E-02 | 1.1903E-01 | 4.4295E-02 | -4.8762E-02 | -8.1669E-02 | -6.1469E-02 |
| 12 | 4.5978 | 5.7384E-02 | -2.7444E-02 | -1.4815E-02 | 4.4844E-02 | 3.8187E-02 | -3.2307E-02 | -3.4226E-02 |
| 13 | -0.63341 | -1.4168E-01 | 1.5246E+00 | -3.8991E+00 | 7.3051E+00 | -9.2624E+00 | 7.7315E+00 | -4.0206E+00 |
| 14 | -2545.3 | -2.3239E-01 | 3.1154E-01 | -1.6476E-01 | -2.9806E-01 | 6.5660E-01 | -6.1497E-01 | 3.1528E-01 |
| 15 | -4.9959 | -2.4934E-01 | 2.1501E-01 | -1.6050E-01 | 8.6766E-02 | -3.1989E-02 | 7.8696E-03 | -1.2317E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -8.9059E-05 | 1.8548E-05 |
| 2 | 9.9634E-02 | -6.6708E-02 |
| 6 | 1.2108E+02 | -2.2495E+02 |
| 7 | -3.0531E+01 | 7.5454E+01 |
| 8 | 1.3083E+03 | -3.5870E+02 |
| 9 | 2.7887E+01 | -5.6250E+00 |
| 10 | 2.2633E+01 | -4.2799E+00 |
| 11 | -5.5690E-03 | 7.1319E-02 |
| 12 | 1.6088E-02 | -4.9737E-04 |
| 13 | 1.1662E+00 | -1.4276E-01 |
| 14 | -8.4157E-02 | 9.0921E-03 |
| 15 | 1.1005E-04 | -4.2423E-06 |

| term | surface 3 | surface 4 |
|---|---|---|
| K | 1.0084 | 24.838 |
| x^4 y^0 | -3.7496E-02 | 2.1076E-02 |
| x^2 y^2 | -7.5272E-02 | 4.4397E-02 |
| x^0 y^4 | -3.7598E-02 | 2.1263E-02 |
| x^6 y^0 | 1.9819E-01 | 1.7712E+00 |
| x^4 y^2 | 5.9005E-01 | 5.3130E+00 |
| x^2 y^4 | 5.9495E-01 | 5.3218E+00 |
| x^0 y^6 | 1.9820E-01 | 1.7711E+00 |
| x^8 y^0 | 2.1566E-01 | -4.4213E+00 |
| x^6 y^2 | 8.5493E-01 | -1.7692E+01 |
| x^4 y^4 | 1.2871E+00 | -2.6470E+01 |
| x^2 y^6 | 8.6457E-01 | -1.7699E+01 |
| x^0 y^8 | 2.1584E-01 | -4.4186E+00 |
| x^10 y^0 | -2.0969E-01 | 6.0912E+00 |
| x^8 y^2 | -1.0547E+00 | 3.0402E+01 |
| x^6 y^4 | -2.1254E+00 | 6.0692E+01 |
| x^4 y^6 | -2.0872E+00 | 6.0829E+01 |
| x^2 y^8 | -1.0430E+00 | 3.0397E+01 |
| x^0 y^10 | -2.0931E-01 | 6.1012E+00 |
| x^12 y^0 | -2.0787E-01 | 2.1821E+01 |
| x^10 y^2 | -1.2462E+00 | 1.3059E+02 |
| x^8 y^4 | -3.1207E+00 | 3.2516E+02 |
| x^6 y^6 | -4.0787E+00 | 4.3454E+02 |
| x^4 y^8 | -3.0881E+00 | 3.2734E+02 |
| x^2 y^10 | -1.2297E+00 | 1.3075E+02 |
| x^0 y^12 | -2.0754E-01 | 2.1845E+01 |
| x^14 y^0 | 2.7505E-01 | -1.0315E+01 |
| x^12 y^2 | 1.9368E+00 | -7.3218E+01 |
| x^10 y^4 | 6.0014E+00 | -2.2921E+02 |
| x^8 y^6 | 9.9666E+00 | -3.7169E+02 |
| x^6 y^8 | 9.8504E+00 | -3.6739E+02 |
| x^4 y^10 | 5.8422E+00 | -2.1516E+02 |
| x^2 y^12 | 1.9829E+00 | -7.2734E+01 |
| x^0 y^14 | 2.7432E-01 | -1.0276E+01 |
| x^16 y^0 | 6.1978E-01 | -1.0341E+02 |
| x^14 y^2 | 4.9811E+00 | -8.3260E+02 |
| x^12 y^4 | 1.8327E+01 | -2.8949E+03 |
| x^10 y^6 | 3.5566E+01 | -5.7047E+03 |
| x^8 y^8 | 4.5057E+01 | -7.4372E+03 |
| x^6 y^10 | 3.4926E+01 | -5.7907E+03 |
| x^4 y^12 | 1.7562E+01 | -2.8787E+03 |
| x^2 y^14 | 5.1382E+00 | -8.3079E+02 |
| x^0 y^16 | 6.1498E-01 | -1.0343E+02 |
| x^18 y^0 | -4.5089E-01 | -1.4659E+02 |
| x^16 y^2 | -4.0249E+00 | -1.3406E+03 |
| x^14 y^4 | -1.3913E+01 | -5.2576E+03 |
| x^12 y^6 | -3.6531E+01 | -1.1588E+04 |
| x^10 y^8 | -6.0083E+01 | -1.7133E+04 |
| x^8 y^10 | -5.9307E+01 | -1.7195E+04 |
| x^6 y^12 | -3.7891E+01 | -1.2102E+04 |
| x^4 y^14 | -1.5831E+01 | -5.1983E+03 |
| x^2 y^16 | -3.5228E+00 | -1.3314E+03 |
| x^0 y^18 | -4.6873E-01 | -1.4700E+02 |
| x^20 y^0 | -3.8868E+00 | 8.5521E+02 |
| x^18 y^2 | -3.8833E+01 | 8.4946E+03 |
| x^16 y^4 | -1.7130E+02 | 3.8198E+04 |
| x^14 y^6 | -4.5337E+02 | 1.0712E+05 |
| x^12 y^8 | -8.2879E+02 | 1.9135E+05 |
| x^10 y^10 | -9.5539E+02 | 2.1394E+05 |
| x^8 y^12 | -8.1944E+02 | 1.9049E+05 |
| x^6 y^14 | -4.6645E+02 | 1.0582E+05 |
| x^4 y^16 | -1.7349E+02 | 3.8771E+04 |
| x^2 y^18 | -3.7329E+01 | 8.4584E+03 |
| x^0 y^20 | -3.9440E+00 | 8.5202E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.337 | mm | 0.00535 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -1.811 | mm | 0.0145 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 3.696 | mm | 0.0296 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 1.728 | mm | 0.0138 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -2.501 | mm | 0.02 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 3.075 | mm | 0.0246 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.929 | mm | 0.0154 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.883 | mm | 0.0231 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 49.495) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (55.225, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.4183, 46.3507) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.523 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.523.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful values** `f_element2` (calculated 3.733), `f_element4` (calculated -2.53): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
