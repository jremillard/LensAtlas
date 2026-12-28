# Wide-angle lens with freeform surfaces, 7 elements, 1.295 mm, f/2

- lens: US11698511B2/embodiment-3
- source: US11698511B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.295
- f_number: 2
- half_field_deg: 58.34
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd., from the patent "Camera optical lens". It has 7
elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.295 mm at f/2, with a half field of 58.34 degrees toward the corner of the image. The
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
- Entrance pupil diameter 0.647.
- Fields, field angle in deg as (x, y): (0, 0), (0, 47.305), (53.29, 0), (52.3746, 44.216).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -3.54 | 0.262 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 1.621 | 0.164 | air | R2 in the patent |
| 3 | even asphere | 1.637 | 0.355 | 1.64 / 23.54 | R3 in the patent, element 2 |
| 4 | even asphere | 3.977 | 0.259 | air | R4 in the patent |
| 5 | sphere | infinity | 0.058 | air | S1 in the patent, stop |
| 6 | even asphere | 2.272 | 0.603 | 1.545 / 55.81 | R5 in the patent, element 3 |
| 7 | even asphere | -1.737 | 0.182 | air | R6 in the patent |
| 8 | even asphere | -8.962 | 0.244 | 1.6613 / 20.37 | R7 in the patent, element 4 |
| 9 | even asphere | 2.336 | 0.054 | air | R8 in the patent |
| 10 | even asphere | -4.326 | 0.456 | 1.545 / 55.81 | R9 in the patent, element 5 |
| 11 | even asphere | -1.313 | 0.054 | air | R10 in the patent |
| 12 | even asphere | -3.618 | 0.547 | 1.545 / 55.81 | R11 in the patent, element 6 |
| 13 | even asphere | -0.926 | 0.048 | air | R12 in the patent |
| 14 | XY polynomial | 2.422 | 0.808 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | XY polynomial | 1.076 | 0.333 | air | R14 in the patent |
| 16 | sphere | infinity | 0.231 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.296 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -201.35 | 2.5445E-01 | -3.0287E-01 | 2.4610E-01 | -1.3966E-01 | 5.2075E-02 | -1.1141E-02 | 9.9071E-04 |
| 2 | 0.58527 | 5.4492E-01 | -6.9429E-01 | 1.2637E-01 | 8.3418E-01 | -1.8058E+00 | 1.2584E+00 | -2.6580E-01 |
| 3 | 1.03 | -2.6091E-02 | 1.2377E-01 | 1.0968E-01 | -9.1063E-02 | -7.6853E-02 | 7.5039E-02 | 1.4454E-01 |
| 4 | 24.91 | 1.3622E-02 | 1.1026E+00 | -2.2631E+00 | 2.5774E+00 | 7.6317E+00 | -3.1623E+00 | -2.5391E+01 |
| 6 | 3.035 | 7.6913E-02 | -1.4295E-01 | -1.4621E-02 | 4.4695E-01 | 2.4828E-01 | -3.5416E+00 | 2.6236E+00 |
| 7 | 2.8506 | -2.6568E-01 | 6.9332E-02 | -4.3698E-02 | 2.1003E-01 | 5.5698E-01 | 8.4018E-01 | -8.0338E-01 |
| 8 | 106.61 | -1.2708E+00 | 2.1501E+00 | -1.0192E+01 | 4.6290E+01 | -1.4815E+02 | 3.1844E+02 | -4.0343E+02 |
| 9 | -37.2 | -7.1262E-01 | 1.9815E+00 | -6.3346E+00 | 1.3932E+01 | -1.9882E+01 | 1.9817E+01 | -1.3545E+01 |
| 10 | -923.56 | -2.5838E-01 | 1.5940E+00 | -5.9499E+00 | 1.3861E+01 | -2.0565E+01 | 1.9905E+01 | -1.2389E+01 |
| 11 | -8.6428 | -9.5510E-02 | 3.7015E-02 | 6.0189E-02 | 1.8555E-02 | -1.7055E-02 | -2.3587E-02 | -1.4673E-02 |
| 12 | 4.4516 | 4.5247E-02 | -1.6064E-02 | -7.4249E-03 | 1.8567E-02 | 1.2698E-02 | -9.9666E-03 | -8.6117E-03 |
| 13 | -0.63306 | -1.0691E-01 | 9.4655E-01 | -2.0009E+00 | 3.0980E+00 | -3.2463E+00 | 2.2396E+00 | -9.6248E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.7088E-05 | 2.6945E-06 |
| 2 | 1.9701E-02 | -1.0919E-02 |
| 3 | -9.1987E-02 | -6.2599E-01 |
| 4 | -3.0995E+01 | 1.3384E+02 |
| 6 | 2.4751E+01 | -2.6440E+01 |
| 7 | -6.2097E+00 | 1.1515E+01 |
| 8 | 2.5881E+02 | -5.8804E+01 |
| 9 | 5.5172E+00 | -9.1988E-01 |
| 10 | 4.4779E+00 | -6.9984E-01 |
| 11 | -1.1321E-03 | 1.1579E-02 |
| 12 | 2.9737E-03 | -9.3863E-05 |
| 13 | 2.3072E-01 | -2.3345E-02 |

| term | surface 14 | surface 15 |
|---|---|---|
| K | -3826.8 | -4.7969 |
| x^4 y^0 | -2.6216E-01 | -2.7929E-01 |
| x^2 y^2 | -5.1455E-01 | -5.4898E-01 |
| x^0 y^4 | -2.5975E-01 | -2.7313E-01 |
| x^6 y^0 | 3.4503E-01 | 2.3610E-01 |
| x^4 y^2 | 1.0328E+00 | 7.0936E-01 |
| x^2 y^4 | 1.0259E+00 | 7.1097E-01 |
| x^0 y^6 | 3.4286E-01 | 2.3668E-01 |
| x^8 y^0 | -1.8057E-01 | -1.7633E-01 |
| x^6 y^2 | -7.2368E-01 | -7.0602E-01 |
| x^4 y^4 | -1.0844E+00 | -1.0589E+00 |
| x^2 y^6 | -7.2415E-01 | -7.0543E-01 |
| x^0 y^8 | -1.8038E-01 | -1.7656E-01 |
| x^10 y^0 | -3.2768E-01 | 9.5490E-02 |
| x^8 y^2 | -1.6401E+00 | 4.7728E-01 |
| x^6 y^4 | -3.2782E+00 | 9.5452E-01 |
| x^4 y^6 | -3.2754E+00 | 9.5458E-01 |
| x^2 y^8 | -1.6372E+00 | 4.7752E-01 |
| x^0 y^10 | -3.2702E-01 | 9.5425E-02 |
| x^12 y^0 | 7.2227E-01 | -3.5185E-02 |
| x^10 y^2 | 4.3325E+00 | -2.1111E-01 |
| x^8 y^4 | 1.0833E+01 | -5.2779E-01 |
| x^6 y^6 | 1.4445E+01 | -7.0371E-01 |
| x^4 y^8 | 1.0836E+01 | -5.2776E-01 |
| x^2 y^10 | 4.3378E+00 | -2.1101E-01 |
| x^0 y^12 | 7.2243E-01 | -3.5197E-02 |
| x^14 y^0 | -6.7650E-01 | 8.6564E-03 |
| x^12 y^2 | -4.7361E+00 | 6.0598E-02 |
| x^10 y^4 | -1.4207E+01 | 1.8179E-01 |
| x^8 y^6 | -2.3677E+01 | 3.0299E-01 |
| x^6 y^8 | -2.3677E+01 | 3.0299E-01 |
| x^4 y^10 | -1.4204E+01 | 1.8180E-01 |
| x^2 y^12 | -4.7320E+00 | 6.0628E-02 |
| x^0 y^14 | -6.7640E-01 | 8.6557E-03 |
| x^16 y^0 | 3.4678E-01 | -1.3549E-03 |
| x^14 y^2 | 2.7740E+00 | -1.0839E-02 |
| x^12 y^4 | 9.7103E+00 | -3.7936E-02 |
| x^10 y^6 | 1.9421E+01 | -7.5873E-02 |
| x^8 y^8 | 2.4276E+01 | -9.4841E-02 |
| x^6 y^10 | 1.9421E+01 | -7.5874E-02 |
| x^4 y^12 | 9.7118E+00 | -3.7941E-02 |
| x^2 y^14 | 2.7759E+00 | -1.0833E-02 |
| x^0 y^16 | 3.4679E-01 | -1.3550E-03 |
| x^18 y^0 | -9.2589E-02 | 1.2103E-04 |
| x^16 y^2 | -8.3329E-01 | 1.0891E-03 |
| x^14 y^4 | -3.3324E+00 | 4.3578E-03 |
| x^12 y^6 | -7.7757E+00 | 1.0169E-02 |
| x^10 y^8 | -1.1664E+01 | 1.5251E-02 |
| x^8 y^10 | -1.1668E+01 | 1.5249E-02 |
| x^6 y^12 | -7.7765E+00 | 1.0163E-02 |
| x^4 y^14 | -3.3335E+00 | 4.3528E-03 |
| x^2 y^16 | -8.3342E-01 | 1.0911E-03 |
| x^0 y^18 | -9.2582E-02 | 1.2107E-04 |
| x^20 y^0 | 9.9922E-03 | -4.6810E-06 |
| x^18 y^2 | 1.0004E-01 | -4.6866E-05 |
| x^16 y^4 | 4.5048E-01 | -2.1030E-04 |
| x^14 y^6 | 1.2011E+00 | -5.6025E-04 |
| x^12 y^8 | 2.1010E+00 | -9.8082E-04 |
| x^10 y^10 | 2.5195E+00 | -1.1779E-03 |
| x^8 y^12 | 2.0984E+00 | -9.7983E-04 |
| x^6 y^14 | 1.1996E+00 | -5.6354E-04 |
| x^4 y^16 | 4.4739E-01 | -2.1174E-04 |
| x^2 y^18 | 9.8033E-02 | -4.3498E-05 |
| x^0 y^20 | 9.9650E-03 | -4.6113E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.295 | mm | 0.00518 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -1.998 | mm | 0.016 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 4.064 | mm | 0.0325 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 1.9 | mm | 0.051 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -2.747 | mm | 0.022 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 3.269 | mm | 0.0262 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 2.122 | mm | 0.017 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -4.49 | mm | 0.0359 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 47.305) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.29, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (52.3746, 44.216) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.954 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.954.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful values** `f_element2` (calculated 4.104), `f_element4` (calculated -2.778): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
