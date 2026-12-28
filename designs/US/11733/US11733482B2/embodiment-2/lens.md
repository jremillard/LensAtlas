# Miniature camera lens with freeform surfaces, 6 elements, 4.238 mm, f/1.85

- lens: US11733482B2/embodiment-2
- source: US11733482B2
- example: Embodiment 2, tables 4, 5, 6
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.238
- f_number: 1.85
- half_field_deg: 42.78
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 14) and 10 even aspheres. The
focal length is 4.238 mm at f/1.85, with a half field of 42.78 degrees toward the corner of the
image. The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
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
- Stop: surface 3.
- Entrance pupil diameter 2.291.
- Fields, field angle in deg as (x, y): (0, 0), (0, 29.265), (36.92, 0), (36.5122, 29.0398).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2.286 | 0.632 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 13.782 | 0.03 | air | R2 in the patent |
| 3 | sphere | infinity | 0.03 | air | S1 in the patent, stop |
| 4 | XY polynomial | 4.91 | 0.27 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 5 | XY polynomial | 3.59 | 0.511 | air | R4 in the patent |
| 6 | even asphere | -16.831 | 0.684 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | 6.593 | 0.074 | air | R6 in the patent |
| 8 | even asphere | 3.152 | 0.33 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 2.697 | 0.213 | air | R8 in the patent |
| 10 | even asphere | 5.256 | 0.953 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -1.488 | 0.582 | air | R10 in the patent |
| 12 | even asphere | -9.306 | 0.515 | 1.5438 / 56.03 | R11 in the patent, element 6 |
| 13 | even asphere | 1.654 | 0.5 | air | R12 in the patent |
| 14 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R13 in the patent |
| 15 | sphere | infinity | 0.367 | air | R14 in the patent, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.37373 | 2.4243E-03 | 1.3562E-02 | -3.1531E-02 | 3.3609E-02 | -1.9431E-02 | 3.8532E-03 | 0 |
| 2 | 14.471 | -3.2732E-02 | 9.1242E-03 | 6.0780E-02 | -1.5463E-01 | 1.5283E-01 | -7.1847E-02 | 1.3339E-02 |
| 6 | 84.342 | -4.2286E-02 | 2.7996E-02 | -1.7559E-01 | 2.8516E-01 | -2.3409E-01 | 7.5428E-02 | 0 |
| 7 | 13.473 | -4.4670E-01 | 1.2063E+00 | -2.5360E+00 | 3.3110E+00 | -2.7713E+00 | 1.4456E+00 | -4.4339E-01 |
| 8 | -53.283 | -4.5208E-01 | 1.0541E+00 | -1.8954E+00 | 2.0058E+00 | -1.2194E+00 | 3.4821E-01 | 8.0887E-03 |
| 9 | -38.268 | -2.5250E-01 | 4.7587E-01 | -7.3680E-01 | 7.1736E-01 | -4.5421E-01 | 1.8901E-01 | -5.0402E-02 |
| 10 | -18.893 | -1.3659E-01 | 2.2415E-01 | -2.3297E-01 | 1.4560E-01 | -5.7541E-02 | 1.4400E-02 | -2.2462E-03 |
| 11 | -2.7819 | -1.4864E-02 | -1.7749E-02 | 4.7163E-02 | -3.9813E-02 | 1.7964E-02 | -4.6536E-03 | 6.9225E-04 |
| 12 | 4.6421 | -1.0735E-01 | 5.9756E-02 | -2.9939E-02 | 1.0516E-02 | -2.2455E-03 | 2.9162E-04 | -2.2734E-05 |
| 13 | -7.067 | -4.7035E-02 | 1.6092E-02 | -4.3860E-03 | 8.1035E-04 | -1.0110E-04 | 8.3526E-06 | -4.4226E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 7.0375E-02 | -3.9701E-03 |
| 8 | -2.8069E-02 | 4.6045E-03 |
| 9 | 7.8561E-03 | -5.4113E-04 |
| 10 | 2.0759E-04 | -9.1176E-06 |
| 11 | -5.4968E-05 | 1.8023E-06 |
| 12 | 9.8350E-07 | -1.8222E-08 |
| 13 | 1.4051E-08 | -2.1199E-10 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | -15.648 | -4.491 |
| x^4 y^0 | -3.2058E-02 | -1.7017E-02 |
| x^2 y^2 | -6.4313E-02 | -3.4792E-02 |
| x^0 y^4 | -3.1998E-02 | -1.7020E-02 |
| x^6 y^0 | 2.6129E-02 | 3.0169E-02 |
| x^4 y^2 | 8.0783E-02 | 9.4677E-02 |
| x^2 y^4 | 8.0253E-02 | 9.2725E-02 |
| x^0 y^6 | 2.6110E-02 | 3.0510E-02 |
| x^8 y^0 | 2.6535E-02 | -6.5307E-02 |
| x^6 y^2 | 1.0115E-01 | -2.6867E-01 |
| x^4 y^4 | 1.5208E-01 | -4.0097E-01 |
| x^2 y^6 | 1.0362E-01 | -2.6266E-01 |
| x^0 y^8 | 2.6512E-02 | -6.5948E-02 |
| x^10 y^0 | -7.0937E-02 | 1.2973E-01 |
| x^8 y^2 | -3.5431E-01 | 6.4959E-01 |
| x^6 y^4 | -7.0991E-01 | 1.3001E+00 |
| x^4 y^6 | -7.0874E-01 | 1.2966E+00 |
| x^2 y^8 | -3.5398E-01 | 6.4880E-01 |
| x^0 y^10 | -7.1073E-02 | 1.2964E-01 |
| x^12 y^0 | 6.0798E-02 | -1.2074E-01 |
| x^10 y^2 | 3.7049E-01 | -7.1702E-01 |
| x^8 y^4 | 9.2789E-01 | -1.7884E+00 |
| x^6 y^6 | 1.2509E+00 | -2.3800E+00 |
| x^4 y^8 | 9.1705E-01 | -1.7952E+00 |
| x^2 y^10 | 3.6796E-01 | -7.2213E-01 |
| x^0 y^12 | 6.0780E-02 | -1.2029E-01 |
| x^14 y^0 | -1.5389E-02 | 4.8659E-02 |
| x^12 y^2 | -1.1109E-01 | 3.3594E-01 |
| x^10 y^4 | -3.3547E-01 | 1.0006E+00 |
| x^8 y^6 | -5.6605E-01 | 1.6679E+00 |
| x^6 y^8 | -5.6804E-01 | 1.6623E+00 |
| x^4 y^10 | -3.2534E-01 | 1.0117E+00 |
| x^2 y^12 | -1.1050E-01 | 3.3800E-01 |
| x^0 y^14 | -1.5262E-02 | 4.8570E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.238 | mm | 0.017 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 4.916 | mm | 0.0393 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -21.136 | mm | 0.169 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -8.576 | mm | 0.0686 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -38.498 | mm | 0.308 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 2.232 | mm | 0.0179 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.53 | mm | 0.0202 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 29.265) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (36.92, 0) deg | 3.2 | mm | 0.064 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (36.5122, 29.0398) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful values** `f` (calculated 4.256), `f_element2` (calculated -21.41), `f_element4`
  (calculated -38.89): the focal lengths of this patent do not belong to the d line, although the
  table gives indices without naming another line. With the indices at 0.5461 µm, estimated from the
  Abbe numbers, all of these agree.
- **Doubtful value** `ih_d`: printed 4, calculated 4.085. No misprint was found that explains it.
- A second AI compared the numbers with the source. What it found is corrected here: the polynomial
  order in the description.
