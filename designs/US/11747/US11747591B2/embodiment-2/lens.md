# Miniature camera lens with freeform surfaces, 5 elements, 3.7 mm, f/2.2

- lens: US11747591B2/embodiment-2
- source: US11747591B2
- example: Embodiment 2, tables 4, 5, 6
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 3.7 mm at f/2.2, with a half field of 39 degrees toward the corner of the image. The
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
- Stop: surface 1.
- Entrance pupil diameter 1.682.
- Fields, field angle in deg as (x, y): (0, 0), (0, 25.625), (32.825, 0), (32.9363, 25.9137).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.247 | air | S1 in the patent, stop |
| 2 | even asphere | 1.502 | 0.7 | 1.544 / 56.4 | R1 in the patent, element 1 |
| 3 | even asphere | 4.924 | 0.432 | air | R2 in the patent |
| 4 | even asphere | -4.437 | 0.22 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 5 | even asphere | -14.286 | 0.076 | air | R4 in the patent |
| 6 | even asphere | 5.207 | 0.755 | 1.544 / 56.4 | R5 in the patent, element 3 |
| 7 | even asphere | 29.965 | 0.219 | air | R6 in the patent |
| 8 | even asphere | -21.334 | 0.555 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | -8.212 | 0.06 | air | R8 in the patent |
| 10 | XY polynomial | 2.738 | 0.802 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | XY polynomial | 1.478 | 0.3 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.395 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.086907 | 6.1392E-03 | -1.6855E-03 | 1.1765E-02 | -1.5735E-02 | 0 | 0 | 0 |
| 3 | 9.1152 | -1.5360E-02 | -4.2893E-02 | 5.9018E-02 | -2.2291E-01 | 2.6032E-01 | -1.3901E-01 | 0 |
| 4 | 20.426 | -5.7434E-02 | -1.0104E-01 | 2.0773E-01 | -4.2922E-01 | 5.7788E-01 | -2.0460E-01 | 0 |
| 5 | -10 | -6.3558E-02 | -1.1590E-01 | 1.6960E-01 | -1.1876E-01 | 8.7149E-02 | 2.0501E-02 | 0 |
| 6 | 2.9034 | -3.6076E-02 | -5.8218E-02 | 4.2200E-02 | -1.3622E-02 | -1.7340E-02 | 1.3005E-02 | 0 |
| 7 | 10 | 7.7559E-02 | -2.7202E-01 | 3.6902E-01 | -3.4935E-01 | 2.0032E-01 | -6.5555E-02 | 9.4630E-03 |
| 8 | 10 | 2.3577E-01 | -3.7739E-01 | 2.7467E-01 | -1.3089E-01 | 2.2687E-02 | 9.4982E-04 | 0 |
| 9 | 5.578 | 1.9083E-01 | -2.1048E-01 | 1.3309E-01 | -6.1401E-02 | 1.9519E-02 | -3.8099E-03 | 4.0327E-04 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | -1.7688E-05 |

| term | surface 10 | surface 11 |
|---|---|---|
| K | -2.7898 | -5.8961 |
| x^4 y^0 | -1.6185E-01 | -9.1804E-02 |
| x^2 y^2 | -3.2371E-01 | -1.8310E-01 |
| x^0 y^4 | -1.6257E-01 | -9.2721E-02 |
| x^6 y^0 | 4.3385E-03 | 3.6518E-02 |
| x^4 y^2 | 1.2931E-02 | 1.0943E-01 |
| x^2 y^4 | 1.3099E-02 | 1.0857E-01 |
| x^0 y^6 | 5.6711E-03 | 3.7774E-02 |
| x^8 y^0 | 5.1636E-02 | -1.2675E-02 |
| x^6 y^2 | 2.0689E-01 | -5.0656E-02 |
| x^4 y^4 | 3.1073E-01 | -7.5358E-02 |
| x^2 y^6 | 2.0553E-01 | -5.0459E-02 |
| x^0 y^8 | 5.1058E-02 | -1.3342E-02 |
| x^10 y^0 | -2.6788E-02 | 3.5765E-03 |
| x^8 y^2 | -1.3414E-01 | 1.7870E-02 |
| x^6 y^4 | -2.6803E-01 | 3.5694E-02 |
| x^4 y^6 | -2.6810E-01 | 3.5532E-02 |
| x^2 y^8 | -1.3366E-01 | 1.7874E-02 |
| x^0 y^10 | -2.6929E-02 | 3.7035E-03 |
| x^12 y^0 | 4.5216E-03 | -8.6551E-04 |
| x^10 y^2 | 2.7081E-02 | -5.1929E-03 |
| x^8 y^4 | 6.7702E-02 | -1.3025E-02 |
| x^6 y^6 | 9.0111E-02 | -1.7257E-02 |
| x^4 y^8 | 6.7971E-02 | -1.3039E-02 |
| x^2 y^10 | 2.7197E-02 | -5.1812E-03 |
| x^0 y^12 | 4.5598E-03 | -8.4952E-04 |
| x^14 y^0 | 5.4036E-04 | 1.7829E-04 |
| x^12 y^2 | 3.7898E-03 | 1.2479E-03 |
| x^10 y^4 | 1.1387E-02 | 3.7528E-03 |
| x^8 y^6 | 1.8875E-02 | 6.2541E-03 |
| x^6 y^8 | 1.8986E-02 | 6.2392E-03 |
| x^4 y^10 | 1.1352E-02 | 3.7611E-03 |
| x^2 y^12 | 3.7777E-03 | 1.2416E-03 |
| x^0 y^14 | 5.7313E-04 | 1.7161E-04 |
| x^16 y^0 | -3.2868E-04 | -2.7457E-05 |
| x^14 y^2 | -2.6240E-03 | -2.2015E-04 |
| x^12 y^4 | -9.1978E-03 | -7.6862E-04 |
| x^10 y^6 | -1.8371E-02 | -1.5406E-03 |
| x^8 y^8 | -2.2966E-02 | -1.9357E-03 |
| x^6 y^10 | -1.8402E-02 | -1.5268E-03 |
| x^4 y^12 | -9.2147E-03 | -7.6552E-04 |
| x^2 y^14 | -2.6355E-03 | -2.2485E-04 |
| x^0 y^16 | -3.2249E-04 | -2.9087E-05 |
| x^18 y^0 | 4.7653E-05 | 2.5620E-06 |
| x^16 y^2 | 4.2988E-04 | 2.3046E-05 |
| x^14 y^4 | 1.7202E-03 | 9.2250E-05 |
| x^12 y^6 | 4.0116E-03 | 2.1476E-04 |
| x^10 y^8 | 6.0340E-03 | 3.2138E-04 |
| x^8 y^10 | 6.0162E-03 | 3.2427E-04 |
| x^6 y^12 | 3.9981E-03 | 2.1590E-04 |
| x^4 y^14 | 1.7134E-03 | 9.1360E-05 |
| x^2 y^16 | 4.2676E-04 | 2.2386E-05 |
| x^0 y^18 | 4.2981E-05 | 3.1955E-06 |
| x^20 y^0 | -2.3980E-06 | -1.0328E-07 |
| x^18 y^2 | -2.4371E-05 | -1.0115E-06 |
| x^16 y^4 | -1.0962E-04 | -4.6729E-06 |
| x^14 y^6 | -2.9271E-04 | -1.2190E-05 |
| x^12 y^8 | -5.1215E-04 | -2.1577E-05 |
| x^10 y^10 | -6.1611E-04 | -2.4736E-05 |
| x^8 y^12 | -5.0969E-04 | -2.2659E-05 |
| x^6 y^14 | -2.8901E-04 | -1.3012E-05 |
| x^4 y^16 | -1.0386E-04 | -4.5155E-06 |
| x^2 y^18 | -2.4601E-05 | -1.8579E-07 |
| x^0 y^20 | -1.9783E-06 | -1.4267E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.691 | mm | 0.0295 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -9.432 | mm | 0.0755 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 11.413 | mm | 0.0913 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 19.057 | mm | 0.152 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -6.292 | mm | 0.0503 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 25.625) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (32.825, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (32.9363, 25.9137) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.724 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.724.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Misprints corrected**: surface 10 (R9 in the patent), x^4 y^12: 9.2147E-03 is printed,
  -9.2147E-03 is used; surface 10 (R9 in the patent), x^14 y^6: 2.9271E-04 is printed, -2.9271E-04
  is used; surface 11 (R10 in the patent), x^4 y^12: 7.6552E-04 is printed, -7.6552E-04 is used;
  surface 11 (R10 in the patent), x^14 y^6: 1.2190E-05 is printed, -1.2190E-05 is used; surface 10
  (R9 in the patent), K: 2.7898E+00 is printed, -2.7898E+00 is used; surface 11 (R10 in the patent),
  K: 5.8961E+00 is printed, -5.8961E+00 is used. The axis hardly changes, but with the printed K the
  light off the axis is totally reflected at surface 11, and the signs of the four XY terms follow
  from their neighbors.
- The stop lies 0.247 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -9.551), `f_element4` (calculated 19.3), `f_element5`
  (calculated -6.362): the focal lengths of this patent do not belong to the d line, although the
  table gives indices without naming another line. With the indices at 0.5461 µm, estimated from the
  Abbe numbers, all of these agree.
- A second AI compared the numbers with the source. What it found is corrected here: the polynomial
  order in the description, or notes.
