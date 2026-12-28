# Wide-angle lens with freeform surfaces, 7 elements, 1.327 mm, f/2

- lens: US11835685B2/embodiment-3
- source: US11835685B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.327
- f_number: 2
- half_field_deg: 60.215
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd., from the patent "Camera optical lens". It has 7
elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.327 mm at f/2, with a half field of 60.215 degrees toward the corner of the image. The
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
- Entrance pupil diameter 0.664.
- Fields, field angle in deg as (x, y): (0, 0), (0, 49.495), (55.225, 0), (54.4183, 46.3507).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -3.196 | 0.24 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 1.475 | 0.15 | air | R2 in the patent |
| 3 | XY polynomial | 1.494 | 0.321 | 1.64 / 23.54 | R3 in the patent, element 2 |
| 4 | XY polynomial | 3.651 | 0.238 | air | R4 in the patent |
| 5 | sphere | infinity | 0.052 | air | S1 in the patent, stop |
| 6 | even asphere | 2.068 | 0.549 | 1.545 / 55.81 | R5 in the patent, element 3 |
| 7 | even asphere | -1.578 | 0.166 | air | R6 in the patent |
| 8 | even asphere | -8.149 | 0.222 | 1.6613 / 20.37 | R7 in the patent, element 4 |
| 9 | even asphere | 2.129 | 0.051 | air | R8 in the patent |
| 10 | even asphere | -4.214 | 0.417 | 1.545 / 55.81 | R9 in the patent, element 5 |
| 11 | even asphere | -1.24 | 0.05 | air | R10 in the patent |
| 12 | even asphere | -3.286 | 0.501 | 1.545 / 55.81 | R11 in the patent, element 6 |
| 13 | even asphere | -0.842 | 0.049 | air | R12 in the patent |
| 14 | even asphere | 2.968 | 0.735 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | 0.947 | 0.303 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.269 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -202.69 | 3.3868E-01 | -4.8766E-01 | 4.7969E-01 | -3.2925E-01 | 1.4862E-01 | -3.8455E-02 | 4.1391E-03 |
| 2 | 0.58971 | 7.2529E-01 | -1.1181E+00 | 2.4630E-01 | 1.9670E+00 | -5.1522E+00 | 4.3442E+00 | -1.1103E+00 |
| 6 | 3.0506 | 1.0294E-01 | -2.2869E-01 | -2.7075E-02 | 1.0356E+00 | 6.3532E-01 | -1.2388E+01 | 1.0339E+01 |
| 7 | 2.8717 | -3.5718E-01 | 1.0725E-01 | -8.8031E-02 | 4.8982E-01 | 1.5800E+00 | 2.8874E+00 | -3.1915E+00 |
| 8 | 105.24 | -1.6902E+00 | 3.4654E+00 | -1.9859E+01 | 1.0914E+02 | -4.2271E+02 | 1.0993E+03 | -1.6852E+03 |
| 9 | -35.452 | -9.4747E-01 | 3.1917E+00 | -1.2344E+01 | 3.2852E+01 | -5.6724E+01 | 6.8416E+01 | -5.6579E+01 |
| 10 | -985.18 | -3.4688E-01 | 2.5642E+00 | -1.1597E+01 | 3.2683E+01 | -5.8675E+01 | 6.8716E+01 | -5.1751E+01 |
| 11 | -9.0085 | -1.2348E-01 | 6.2500E-02 | 1.1903E-01 | 4.4299E-02 | -4.8757E-02 | -8.1660E-02 | -6.1456E-02 |
| 12 | 4.5977 | 5.7382E-02 | -2.7443E-02 | -1.4813E-02 | 4.4846E-02 | 3.8188E-02 | -3.2306E-02 | -3.4225E-02 |
| 13 | -0.6334 | -1.4168E-01 | 1.5245E+00 | -3.8991E+00 | 7.3051E+00 | -9.2624E+00 | 7.7315E+00 | -4.0206E+00 |
| 14 | -2638.4 | -2.3239E-01 | 3.1154E-01 | -1.6476E-01 | -2.9806E-01 | 6.5660E-01 | -6.1497E-01 | 3.1528E-01 |
| 15 | -4.9899 | -2.4938E-01 | 2.1501E-01 | -1.6050E-01 | 8.6766E-02 | -3.1989E-02 | 7.8696E-03 | -1.2317E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -8.8892E-05 | 1.8692E-05 |
| 2 | 9.9473E-02 | -6.7030E-02 |
| 6 | 1.2105E+02 | -2.2505E+02 |
| 7 | -3.0536E+01 | 7.5441E+01 |
| 8 | 1.3083E+03 | -3.5868E+02 |
| 9 | 2.7887E+01 | -5.6250E+00 |
| 10 | 2.2633E+01 | -4.2799E+00 |
| 11 | -5.5516E-03 | 7.1341E-02 |
| 12 | 1.6088E-02 | -4.9774E-04 |
| 13 | 1.1662E+00 | -1.4276E-01 |
| 14 | -8.4158E-02 | 9.0919E-03 |
| 15 | 1.1005E-04 | -4.2424E-06 |

| term | surface 3 | surface 4 |
|---|---|---|
| K | 1.0084 | 24.843 |
| x^4 y^0 | -3.7468E-02 | 2.1163E-02 |
| x^2 y^2 | -7.4669E-02 | 4.5617E-02 |
| x^0 y^4 | -3.7596E-02 | 2.1243E-02 |
| x^6 y^0 | 1.9814E-01 | 1.7715E+00 |
| x^4 y^2 | 5.8861E-01 | 5.3032E+00 |
| x^2 y^4 | 5.9553E-01 | 5.3182E+00 |
| x^0 y^6 | 1.9822E-01 | 1.7708E+00 |
| x^8 y^0 | 2.1558E-01 | -4.4210E+00 |
| x^6 y^2 | 8.5301E-01 | -1.7743E+01 |
| x^4 y^4 | 1.2829E+00 | -2.6474E+01 |
| x^2 y^6 | 8.6366E-01 | -1.7737E+01 |
| x^0 y^8 | 2.1586E-01 | -4.4188E+00 |
| x^10 y^0 | -2.0978E-01 | 6.0910E+00 |
| x^8 y^2 | -1.0558E+00 | 3.0327E+01 |
| x^6 y^4 | -2.1445E+00 | 6.0228E+01 |
| x^4 y^6 | -2.0941E+00 | 6.0615E+01 |
| x^2 y^8 | -1.0476E+00 | 3.0294E+01 |
| x^0 y^10 | -2.0932E-01 | 6.1023E+00 |
| x^12 y^0 | -2.0793E-01 | 2.1819E+01 |
| x^10 y^2 | -1.2476E+00 | 1.3054E+02 |
| x^8 y^4 | -3.1147E+00 | 3.2318E+02 |
| x^6 y^6 | -4.1039E+00 | 4.3169E+02 |
| x^4 y^8 | -3.1155E+00 | 3.2684E+02 |
| x^2 y^10 | -1.2405E+00 | 1.3054E+02 |
| x^0 y^12 | -2.0784E-01 | 2.1850E+01 |
| x^14 y^0 | 2.7507E-01 | -1.0326E+01 |
| x^12 y^2 | 1.9319E+00 | -7.3075E+01 |
| x^10 y^4 | 6.1506E+00 | -2.2820E+02 |
| x^8 y^6 | 9.9379E+00 | -3.8882E+02 |
| x^6 y^8 | 9.8404E+00 | -3.7362E+02 |
| x^4 y^10 | 5.7758E+00 | -2.1428E+02 |
| x^2 y^12 | 1.9634E+00 | -7.3202E+01 |
| x^0 y^14 | 2.7308E-01 | -1.0268E+01 |
| x^16 y^0 | 6.1998E-01 | -1.0345E+02 |
| x^14 y^2 | 4.9669E+00 | -8.3172E+02 |
| x^12 y^4 | 1.8793E+01 | -2.8481E+03 |
| x^10 y^6 | 3.6120E+01 | -5.7355E+03 |
| x^8 y^8 | 4.5050E+01 | -7.5229E+03 |
| x^6 y^10 | 3.4990E+01 | -5.7536E+03 |
| x^4 y^12 | 1.7472E+01 | -2.8690E+03 |
| x^2 y^14 | 5.1115E+00 | -8.3208E+02 |
| x^0 y^16 | 6.1102E-01 | -1.0340E+02 |
| x^18 y^0 | -4.5028E-01 | -1.4674E+02 |
| x^16 y^2 | -4.0603E+00 | -1.3372E+03 |
| x^14 y^4 | -1.2827E+01 | -5.0067E+03 |
| x^12 y^6 | -3.4377E+01 | -1.0579E+04 |
| x^10 y^8 | -5.7278E+01 | -1.7685E+04 |
| x^8 y^10 | -5.5177E+01 | -1.7111E+04 |
| x^6 y^12 | -3.6876E+01 | -1.1797E+04 |
| x^4 y^14 | -1.5787E+01 | -5.1561E+03 |
| x^2 y^16 | -3.5413E+00 | -1.3370E+03 |
| x^0 y^18 | -4.8042E-01 | -1.4709E+02 |
| x^20 y^0 | -3.8853E+00 | 8.5470E+02 |
| x^18 y^2 | -3.8914E+01 | 8.5060E+03 |
| x^16 y^4 | -1.6895E+02 | 3.9267E+04 |
| x^14 y^6 | -4.4497E+02 | 1.1922E+05 |
| x^12 y^8 | -8.2343E+02 | 1.9000E+05 |
| x^10 y^10 | -9.4866E+02 | 2.1396E+05 |
| x^8 y^12 | -8.0520E+02 | 1.9610E+05 |
| x^6 y^14 | -4.6039E+02 | 1.0703E+05 |
| x^4 y^16 | -1.7265E+02 | 3.8888E+04 |
| x^2 y^18 | -3.7283E+01 | 8.4281E+03 |
| x^0 y^20 | -3.9772E+00 | 8.5070E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.327 | mm | 0.00531 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -1.81 | mm | 0.0145 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 3.696 | mm | 0.0296 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 1.73 | mm | 0.0138 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -2.5 | mm | 0.051 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 3.06 | mm | 0.0245 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.929 | mm | 0.0154 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.917 | mm | 0.0233 | printed | tables and text next to them |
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
- **Doubtful value** `f_element2` (calculated 3.734): the focal lengths of this patent do not belong
  to the d line, although the table gives indices without naming another line. With the indices at
  0.555 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
