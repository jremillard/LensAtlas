# Miniature camera lens with freeform surfaces, 5 elements, 3.54 mm, f/2

- lens: US11835791B2/embodiment-1
- source: US11835791B2
- example: Embodiment 1, tables 1, 2, 3
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 2
- half_field_deg: 43.565
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 3.54 mm at f/2, with a half field of 43.565 degrees toward the corner of the image.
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
- Entrance pupil diameter 1.77.
- Fields, field angle in deg as (x, y): (0, 0), (0, 32.225), (35.495, 0), (35.4656, 32.2187).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.279 | air | S1 in the patent, stop |
| 2 | even asphere | 1.47 | 0.511 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 3 | even asphere | 6.612 | 0.172 | air | R2 in the patent |
| 4 | even asphere | -4.465 | 0.21 | 1.67 / 19.39 | R3 in the patent, element 2 |
| 5 | even asphere | -40.088 | 0.203 | air | R4 in the patent |
| 6 | even asphere | 15.217 | 0.312 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -18.722 | 0.655 | air | R6 in the patent |
| 8 | even asphere | -10.033 | 0.544 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | -1.783 | 0.401 | air | R8 in the patent |
| 10 | XY polynomial | 5.837 | 0.501 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | XY polynomial | 1.148 | 0.355 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.308 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10694 | -1.8014E-03 | 1.1418E-01 | -9.0120E-01 | 4.3294E+00 | -1.2316E+01 | 2.1408E+01 | -2.2329E+01 |
| 3 | 21.373 | 1.9047E-03 | -1.6352E-01 | 1.8814E+00 | -1.1423E+01 | 4.1600E+01 | -9.2272E+01 | 1.2076E+02 |
| 4 | -141.89 | -4.5541E-02 | 1.5331E-01 | 1.3335E+00 | -1.0352E+01 | 3.7378E+01 | -8.1118E+01 | 1.0557E+02 |
| 5 | 1962.2 | 1.5073E-01 | -2.6336E-01 | 2.9508E+00 | -1.7511E+01 | 6.0648E+01 | -1.2679E+02 | 1.5704E+02 |
| 6 | -59.276 | -1.9497E-01 | 6.7150E-01 | -5.3649E+00 | 2.6892E+01 | -8.9158E+01 | 1.8692E+02 | -2.3709E+02 |
| 7 | 313.12 | -1.3847E-01 | 2.7738E-01 | -1.6950E+00 | 6.0166E+00 | -1.4446E+01 | 2.2410E+01 | -2.1279E+01 |
| 8 | 29.608 | -4.2514E-03 | -8.1464E-03 | -2.0692E-01 | 4.7434E-01 | -5.2416E-01 | 3.2927E-01 | -1.2014E-01 |
| 9 | -0.16873 | 1.7285E-02 | -2.3616E-03 | -6.8099E-02 | 1.1639E-01 | -7.3115E-02 | 2.3859E-02 | -4.3505E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.2883E+01 | -3.1796E+00 |
| 3 | -8.5400E+01 | 2.5036E+01 |
| 4 | -7.5170E+01 | 2.2296E+01 |
| 5 | -1.0561E+02 | 2.9701E+01 |
| 6 | 1.6485E+02 | -4.7810E+01 |
| 7 | 1.1125E+01 | -2.4077E+00 |
| 8 | 2.4084E-02 | -2.0868E-03 |
| 9 | 4.2636E-04 | -1.8018E-05 |

| term | surface 10 | surface 11 |
|---|---|---|
| K | -12.27 | -4.402 |
| x^4 y^0 | -3.8286E-01 | -1.9005E-01 |
| x^2 y^2 | -7.6214E-01 | -3.7177E-01 |
| x^0 y^4 | -3.8313E-01 | -1.9031E-01 |
| x^6 y^0 | 2.2104E-01 | 1.4052E-01 |
| x^4 y^2 | 6.6291E-01 | 4.2019E-01 |
| x^2 y^4 | 6.6278E-01 | 4.1949E-01 |
| x^0 y^6 | 2.2147E-01 | 1.4053E-01 |
| x^8 y^0 | -8.7697E-02 | -7.3980E-02 |
| x^6 y^2 | -3.5186E-01 | -2.9572E-01 |
| x^4 y^4 | -5.2762E-01 | -4.4400E-01 |
| x^2 y^6 | -3.5184E-01 | -2.9546E-01 |
| x^0 y^8 | -8.7857E-02 | -7.3967E-02 |
| x^10 y^0 | 4.2056E-02 | 2.7435E-02 |
| x^8 y^2 | 2.1092E-01 | 1.3717E-01 |
| x^6 y^4 | 4.2123E-01 | 2.7440E-01 |
| x^4 y^6 | 4.2125E-01 | 2.7432E-01 |
| x^2 y^8 | 2.1073E-01 | 1.3717E-01 |
| x^0 y^10 | 4.2109E-02 | 2.7437E-02 |
| x^12 y^0 | -1.8515E-02 | -7.0621E-03 |
| x^10 y^2 | -1.1113E-01 | -4.2375E-02 |
| x^8 y^4 | -2.7775E-01 | -1.0593E-01 |
| x^6 y^6 | -3.7031E-01 | -1.4123E-01 |
| x^4 y^8 | -2.7773E-01 | -1.0593E-01 |
| x^2 y^10 | -1.1106E-01 | -4.2379E-02 |
| x^0 y^12 | -1.8524E-02 | -7.0624E-03 |
| x^14 y^0 | 5.2529E-03 | 1.2228E-03 |
| x^12 y^2 | 3.6762E-02 | 8.5601E-03 |
| x^10 y^4 | 1.1030E-01 | 2.5678E-02 |
| x^8 y^6 | 1.8384E-01 | 4.2799E-02 |
| x^6 y^8 | 1.8385E-01 | 4.2803E-02 |
| x^4 y^10 | 1.1028E-01 | 2.5681E-02 |
| x^2 y^12 | 3.6762E-02 | 8.5596E-03 |
| x^0 y^14 | 5.2482E-03 | 1.2227E-03 |
| x^16 y^0 | -8.6829E-04 | -1.3501E-04 |
| x^14 y^2 | -6.9495E-03 | -1.0799E-03 |
| x^12 y^4 | -2.4320E-02 | -3.7785E-03 |
| x^10 y^6 | -4.8634E-02 | -7.5601E-03 |
| x^8 y^8 | -6.0794E-02 | -9.4529E-03 |
| x^6 y^10 | -4.8634E-02 | -7.5592E-03 |
| x^4 y^12 | -2.4323E-02 | -3.7804E-03 |
| x^2 y^14 | -6.9504E-03 | -1.0800E-03 |
| x^0 y^16 | -8.6782E-04 | -1.3503E-04 |
| x^18 y^0 | 7.6867E-05 | 8.5271E-06 |
| x^16 y^2 | 6.9133E-04 | 7.6746E-05 |
| x^14 y^4 | 2.7653E-03 | 3.0681E-04 |
| x^12 y^6 | 6.4527E-03 | 7.1658E-04 |
| x^10 y^8 | 9.6759E-03 | 1.0739E-03 |
| x^8 y^10 | 9.6790E-03 | 1.0754E-03 |
| x^6 y^12 | 6.4525E-03 | 7.1606E-04 |
| x^4 y^14 | 2.7643E-03 | 3.0692E-04 |
| x^2 y^16 | 6.9126E-04 | 7.6789E-05 |
| x^0 y^18 | 7.7205E-05 | 8.5271E-06 |
| x^20 y^0 | -2.8321E-06 | -2.3274E-07 |
| x^18 y^2 | -2.8162E-05 | -2.3323E-06 |
| x^16 y^4 | -1.2687E-04 | -1.0501E-05 |
| x^14 y^6 | -3.3856E-04 | -2.8028E-05 |
| x^12 y^8 | -5.9232E-04 | -4.8964E-05 |
| x^10 y^10 | -7.1197E-04 | -5.8640E-05 |
| x^8 y^12 | -5.9224E-04 | -4.9135E-05 |
| x^6 y^14 | -3.3798E-04 | -2.8016E-05 |
| x^4 y^16 | -1.2711E-04 | -1.0448E-05 |
| x^2 y^18 | -2.7818E-05 | -2.3371E-06 |
| x^0 y^20 | -2.8794E-06 | -2.3237E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.342 | mm | 0.0267 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -7.427 | mm | 0.0594 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 15.404 | mm | 0.123 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.875 | mm | 0.031 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -2.718 | mm | 0.0217 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 32.225) deg | 2.3 | mm | 0.046 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (35.495, 0) deg | 2.6 | mm | 0.052 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (35.4656, 32.2187) deg | 3.47 | mm | 0.0694 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.382 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.382.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.279 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element2` (calculated -7.517): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.5461 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
