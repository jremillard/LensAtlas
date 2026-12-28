# Miniature camera lens with freeform surfaces, 5 elements, 3.566 mm, f/2

- lens: US11835791B2/embodiment-2
- source: US11835791B2
- example: Embodiment 2, tables 4, 5, 6
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.566
- f_number: 2
- half_field_deg: 43.165
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 3.566 mm at f/2, with a half field of 43.165 degrees toward the corner of the image.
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
- Entrance pupil diameter 1.783.
- Fields, field angle in deg as (x, y): (0, 0), (0, 31.985), (35.195, 0), (35.0878, 31.8583).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.279 | air | S1 in the patent, stop |
| 2 | even asphere | 1.467 | 0.511 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 3 | even asphere | 7.055 | 0.176 | air | R2 in the patent |
| 4 | XY polynomial | -4.548 | 0.21 | 1.67 / 19.39 | R3 in the patent, element 2 |
| 5 | XY polynomial | -39.823 | 0.22 | air | R4 in the patent |
| 6 | even asphere | 23.838 | 0.304 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -19.197 | 0.624 | air | R6 in the patent |
| 8 | even asphere | -8.88 | 0.551 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | -1.764 | 0.41 | air | R8 in the patent |
| 10 | even asphere | 4.577 | 0.473 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | 1.111 | 0.351 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.344 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.088779 | -9.4426E-03 | 1.2741E-01 | -9.1536E-01 | 4.3195E+00 | -1.2314E+01 | 2.1416E+01 | -2.2325E+01 |
| 3 | 17.022 | 2.4556E-03 | -1.7272E-01 | 1.8865E+00 | -1.1413E+01 | 4.1599E+01 | -9.2289E+01 | 1.2075E+02 |
| 6 | 117.61 | -1.9509E-01 | 6.5241E-01 | -5.3450E+00 | 2.6907E+01 | -8.9158E+01 | 1.8691E+02 | -2.3709E+02 |
| 7 | 333.22 | -1.4512E-01 | 2.7901E-01 | -1.6970E+00 | 6.0171E+00 | -1.4445E+01 | 2.2412E+01 | -2.1277E+01 |
| 8 | 21.562 | -2.0726E-04 | -1.1422E-02 | -2.0835E-01 | 4.7455E-01 | -5.2397E-01 | 3.2938E-01 | -1.2013E-01 |
| 9 | -0.17556 | 2.1303E-02 | -3.2251E-03 | -6.8579E-02 | 1.1629E-01 | -7.3081E-02 | 2.3875E-02 | -4.3471E-03 |
| 10 | -27.287 | -3.7927E-01 | 2.2117E-01 | -8.7972E-02 | 4.2120E-02 | -1.8515E-02 | 5.2526E-03 | -8.6847E-04 |
| 11 | -4.5597 | -1.9109E-01 | 1.4040E-01 | -7.3939E-02 | 2.7440E-02 | -7.0621E-03 | 1.2228E-03 | -1.3503E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.2880E+01 | -3.1877E+00 |
| 3 | -8.5363E+01 | 2.5042E+01 |
| 6 | 1.6487E+02 | -4.7758E+01 |
| 7 | 1.1125E+01 | -2.4091E+00 |
| 8 | 2.4073E-02 | -2.0980E-03 |
| 9 | 4.2667E-04 | -1.8793E-05 |
| 10 | 7.6821E-05 | -2.8218E-06 |
| 11 | 8.5256E-06 | -2.3251E-07 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | -164.66 | 2000.3 |
| x^4 y^0 | -3.7864E-02 | 1.6895E-01 |
| x^2 y^2 | -7.7876E-02 | 3.3258E-01 |
| x^0 y^4 | -3.7104E-02 | 1.6990E-01 |
| x^6 y^0 | 1.4814E-01 | -2.7096E-01 |
| x^4 y^2 | 4.4149E-01 | -8.1141E-01 |
| x^2 y^4 | 4.4226E-01 | -8.0896E-01 |
| x^0 y^6 | 1.4824E-01 | -2.7082E-01 |
| x^8 y^0 | 1.3426E+00 | 2.9507E+00 |
| x^6 y^2 | 5.3663E+00 | 1.1807E+01 |
| x^4 y^4 | 8.0616E+00 | 1.7719E+01 |
| x^2 y^6 | 5.3635E+00 | 1.1801E+01 |
| x^0 y^8 | 1.3421E+00 | 2.9506E+00 |
| x^10 y^0 | -1.0331E+01 | -1.7491E+01 |
| x^8 y^2 | -5.1644E+01 | -8.7461E+01 |
| x^6 y^4 | -1.0330E+02 | -1.7491E+02 |
| x^4 y^6 | -1.0329E+02 | -1.7490E+02 |
| x^2 y^8 | -5.1646E+01 | -8.7484E+01 |
| x^0 y^10 | -1.0331E+01 | -1.7493E+01 |
| x^12 y^0 | 3.7384E+01 | 6.0675E+01 |
| x^10 y^2 | 2.2433E+02 | 3.6405E+02 |
| x^8 y^4 | 5.6077E+02 | 9.1015E+02 |
| x^6 y^6 | 7.4778E+02 | 1.2135E+03 |
| x^4 y^8 | 5.6075E+02 | 9.1012E+02 |
| x^2 y^10 | 2.2433E+02 | 3.6406E+02 |
| x^0 y^12 | 3.7381E+01 | 6.0673E+01 |
| x^14 y^0 | -8.1144E+01 | -1.2679E+02 |
| x^12 y^2 | -5.6800E+02 | -8.8751E+02 |
| x^10 y^4 | -1.7040E+03 | -2.6626E+03 |
| x^8 y^6 | -2.8400E+03 | -4.4376E+03 |
| x^6 y^8 | -2.8398E+03 | -4.4376E+03 |
| x^4 y^10 | -1.7041E+03 | -2.6626E+03 |
| x^2 y^12 | -5.6799E+02 | -8.8742E+02 |
| x^0 y^14 | -8.1141E+01 | -1.2679E+02 |
| x^16 y^0 | 1.0554E+02 | 1.5700E+02 |
| x^14 y^2 | 8.4426E+02 | 1.2561E+03 |
| x^12 y^4 | 2.9551E+03 | 4.3960E+03 |
| x^10 y^6 | 5.9100E+03 | 8.7921E+03 |
| x^8 y^8 | 7.3877E+03 | 1.0990E+04 |
| x^6 y^10 | 5.9101E+03 | 8.7924E+03 |
| x^4 y^12 | 2.9549E+03 | 4.3961E+03 |
| x^2 y^14 | 8.4432E+02 | 1.2562E+03 |
| x^0 y^16 | 1.0554E+02 | 1.5700E+02 |
| x^18 y^0 | -7.5158E+01 | -1.0568E+02 |
| x^16 y^2 | -6.7652E+02 | -9.5090E+02 |
| x^14 y^4 | -2.7059E+03 | -3.8041E+03 |
| x^12 y^6 | -6.3137E+03 | -8.8762E+03 |
| x^10 y^8 | -9.4709E+03 | -1.3315E+04 |
| x^8 y^10 | -9.4710E+03 | -1.3314E+04 |
| x^6 y^12 | -6.3135E+03 | -8.8768E+03 |
| x^4 y^14 | -2.7059E+03 | -3.8039E+03 |
| x^2 y^16 | -6.7650E+02 | -9.5095E+02 |
| x^0 y^18 | -7.5159E+01 | -1.0567E+02 |
| x^20 y^0 | 2.2346E+01 | 2.9810E+01 |
| x^18 y^2 | 2.2352E+02 | 2.9755E+02 |
| x^16 y^4 | 1.0054E+03 | 1.3406E+03 |
| x^14 y^6 | 2.6821E+03 | 3.5761E+03 |
| x^12 y^8 | 4.6933E+03 | 6.2538E+03 |
| x^10 y^10 | 5.6278E+03 | 7.5084E+03 |
| x^8 y^12 | 4.6913E+03 | 6.2563E+03 |
| x^6 y^14 | 2.6834E+03 | 3.5750E+03 |
| x^4 y^16 | 1.0059E+03 | 1.3398E+03 |
| x^2 y^18 | 2.2335E+02 | 2.9728E+02 |
| x^0 y^20 | 2.2345E+01 | 2.9804E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.566 | mm | 0.0143 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.282 | mm | 0.0263 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -7.59 | mm | 0.0607 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 19.498 | mm | 0.156 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.919 | mm | 0.0314 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -2.82 | mm | 0.0226 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 31.985) deg | 2.3 | mm | 0.046 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (35.195, 0) deg | 2.6 | mm | 0.052 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (35.0878, 31.8583) deg | 3.47 | mm | 0.0694 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.384 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.384.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.279 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element2` (calculated -7.682): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.5461 µm, estimated from the Abbe numbers, all of these agree.
- **Doubtful value** `ih_d`: printed 3.47, calculated 3.343. No misprint was found that explains it.
- A second AI compared the numbers with the source and found no mistake.
