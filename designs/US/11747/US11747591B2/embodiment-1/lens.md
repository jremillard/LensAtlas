# Miniature camera lens with freeform surfaces, 5 elements, 3.611 mm, f/2

- lens: US11747591B2/embodiment-1
- source: US11747591B2
- example: Embodiment 1, tables 1, 2, 3
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.611
- f_number: 2
- half_field_deg: 42.975
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 3.611 mm at f/2, with a half field of 42.975 degrees toward the corner of the image.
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
- Entrance pupil diameter 1.806.
- Fields, field angle in deg as (x, y): (0, 0), (0, 31.73), (34.93, 0), (34.9089, 31.6879).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.286 | air | S1 in the patent, stop |
| 2 | even asphere | 1.468 | 0.516 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 3 | even asphere | 7.015 | 0.178 | air | R2 in the patent |
| 4 | XY polynomial | -4.533 | 0.21 | 1.67 / 19.39 | R3 in the patent, element 2 |
| 5 | XY polynomial | -39.835 | 0.221 | air | R4 in the patent |
| 6 | even asphere | 23.77 | 0.303 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -19.205 | 0.629 | air | R6 in the patent |
| 8 | even asphere | -8.774 | 0.552 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | -1.764 | 0.413 | air | R8 in the patent |
| 10 | even asphere | 4.917 | 0.474 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | 1.119 | 0.351 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.351 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.089119 | -9.4634E-03 | 1.2730E-01 | -9.1550E-01 | 4.3195E+00 | -1.2314E+01 | 2.1416E+01 | -2.2325E+01 |
| 3 | 17.361 | 2.6012E-03 | -1.7267E-01 | 1.8865E+00 | -1.1413E+01 | 4.1599E+01 | -9.2289E+01 | 1.2075E+02 |
| 6 | 104.5 | -1.9501E-01 | 6.5207E-01 | -5.3452E+00 | 2.6907E+01 | -8.9158E+01 | 1.8691E+02 | -2.3709E+02 |
| 7 | 333.03 | -1.4544E-01 | 2.7881E-01 | -1.6971E+00 | 6.0171E+00 | -1.4445E+01 | 2.2412E+01 | -2.1277E+01 |
| 8 | 21.211 | -7.2907E-04 | -1.1119E-02 | -2.0826E-01 | 4.7454E-01 | -5.2399E-01 | 3.2938E-01 | -1.2013E-01 |
| 9 | -0.17612 | 2.1412E-02 | -3.2476E-03 | -6.8585E-02 | 1.1629E-01 | -7.3081E-02 | 2.3875E-02 | -4.3469E-03 |
| 10 | -26.663 | -3.7914E-01 | 2.2117E-01 | -8.7972E-02 | 4.2120E-02 | -1.8515E-02 | 5.2526E-03 | -8.6847E-04 |
| 11 | -4.6545 | -1.9095E-01 | 1.4039E-01 | -7.3940E-02 | 2.7440E-02 | -7.0621E-03 | 1.2228E-03 | -1.3503E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.2881E+01 | -3.1869E+00 |
| 3 | -8.5363E+01 | 2.5041E+01 |
| 6 | 1.6487E+02 | -4.7757E+01 |
| 7 | 1.1125E+01 | -2.4090E+00 |
| 8 | 2.4075E-02 | -2.0972E-03 |
| 9 | 4.2673E-04 | -1.8775E-05 |
| 10 | 7.6821E-05 | -2.8218E-06 |
| 11 | 8.5256E-06 | -2.3251E-07 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | -162.28 | 2001.6 |
| x^4 y^0 | -3.7778E-02 | 1.6878E-01 |
| x^2 y^2 | -7.6860E-02 | 3.3321E-01 |
| x^0 y^4 | -3.6924E-02 | 1.6971E-01 |
| x^6 y^0 | 1.4834E-01 | -2.7108E-01 |
| x^4 y^2 | 4.4248E-01 | -8.1141E-01 |
| x^2 y^4 | 4.4243E-01 | -8.0945E-01 |
| x^0 y^6 | 1.4847E-01 | -2.7070E-01 |
| x^8 y^0 | 1.3427E+00 | 2.9510E+00 |
| x^6 y^2 | 5.3651E+00 | 1.1806E+01 |
| x^4 y^4 | 8.0615E+00 | 1.7722E+01 |
| x^2 y^6 | 5.3638E+00 | 1.1799E+01 |
| x^0 y^8 | 1.3421E+00 | 2.9509E+00 |
| x^10 y^0 | -1.0331E+01 | -1.7491E+01 |
| x^8 y^2 | -5.1646E+01 | -8.7466E+01 |
| x^6 y^4 | -1.0330E+02 | -1.7490E+02 |
| x^4 y^6 | -1.0330E+02 | -1.7491E+02 |
| x^2 y^8 | -5.1650E+01 | -8.7484E+01 |
| x^0 y^10 | -1.0331E+01 | -1.7493E+01 |
| x^12 y^0 | 3.7384E+01 | 6.0675E+01 |
| x^10 y^2 | 2.2433E+02 | 3.6405E+02 |
| x^8 y^4 | 5.6076E+02 | 9.1015E+02 |
| x^6 y^6 | 7.4777E+02 | 1.2135E+03 |
| x^4 y^8 | 5.6074E+02 | 9.1011E+02 |
| x^2 y^10 | 2.2433E+02 | 3.6406E+02 |
| x^0 y^12 | 3.7381E+01 | 6.0672E+01 |
| x^14 y^0 | -8.1145E+01 | -1.2679E+02 |
| x^12 y^2 | -5.6799E+02 | -8.8750E+02 |
| x^10 y^4 | -1.7040E+03 | -2.6626E+03 |
| x^8 y^6 | -2.8400E+03 | -4.4376E+03 |
| x^6 y^8 | -2.8399E+03 | -4.4377E+03 |
| x^4 y^10 | -1.7041E+03 | -2.6625E+03 |
| x^2 y^12 | -5.6798E+02 | -8.8742E+02 |
| x^0 y^14 | -8.1143E+01 | -1.2679E+02 |
| x^16 y^0 | 1.0554E+02 | 1.5700E+02 |
| x^14 y^2 | 8.4426E+02 | 1.2561E+03 |
| x^12 y^4 | 2.9551E+03 | 4.3960E+03 |
| x^10 y^6 | 5.9099E+03 | 8.7921E+03 |
| x^8 y^8 | 7.3877E+03 | 1.0990E+04 |
| x^6 y^10 | 5.9102E+03 | 8.7923E+03 |
| x^4 y^12 | 2.9549E+03 | 4.3961E+03 |
| x^2 y^14 | 8.4432E+02 | 1.2562E+03 |
| x^0 y^16 | 1.0554E+02 | 1.5700E+02 |
| x^18 y^0 | -7.5158E+01 | -1.0567E+02 |
| x^16 y^2 | -6.7654E+02 | -9.5091E+02 |
| x^14 y^4 | -2.7058E+03 | -3.8041E+03 |
| x^12 y^6 | -6.3139E+03 | -8.8763E+03 |
| x^10 y^8 | -9.4707E+03 | -1.3315E+04 |
| x^8 y^10 | -9.4709E+03 | -1.3314E+04 |
| x^6 y^12 | -6.3134E+03 | -8.8767E+03 |
| x^4 y^14 | -2.7060E+03 | -3.8038E+03 |
| x^2 y^16 | -6.7652E+02 | -9.5097E+02 |
| x^0 y^18 | -7.5159E+01 | -1.0566E+02 |
| x^20 y^0 | 2.2349E+01 | 2.9810E+01 |
| x^18 y^2 | 2.2350E+02 | 2.9749E+02 |
| x^16 y^4 | 1.0054E+03 | 1.3406E+03 |
| x^14 y^6 | 2.6817E+03 | 3.5758E+03 |
| x^12 y^8 | 4.6934E+03 | 6.2533E+03 |
| x^10 y^10 | 5.6278E+03 | 7.5091E+03 |
| x^8 y^12 | 4.6912E+03 | 6.2568E+03 |
| x^6 y^14 | 2.6831E+03 | 3.5737E+03 |
| x^4 y^16 | 1.0061E+03 | 1.3397E+03 |
| x^2 y^18 | 2.2335E+02 | 2.9732E+02 |
| x^0 y^20 | 2.2349E+01 | 2.9809E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.611 | mm | 0.0144 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.288 | mm | 0.0263 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -7.56 | mm | 0.0605 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 19.478 | mm | 0.156 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.928 | mm | 0.0314 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -2.773 | mm | 0.0222 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 31.73) deg | 2.3 | mm | 0.046 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (34.93, 0) deg | 2.6 | mm | 0.052 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (34.9089, 31.6879) deg | 3.47 | mm | 0.0694 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.408 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.408.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Misprints corrected**: surface 4 (R3 in the patent), x^8 y^6: -1.8400E+03 is printed,
  -2.8400E+03 is used. With the printed numbers the light does not focus; with these it does.
- The stop lies 0.286 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element2` (calculated -7.653): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.5461 µm, estimated from the Abbe numbers, all of these agree.
- **Doubtful value** `ih_d`: printed 3.47, calculated 3.33. No misprint was found that explains it.
- A second AI compared the numbers with the source and found no mistake.
