# Miniature camera lens with freeform surfaces, 5 elements, 3.7 mm, f/2.2

- lens: US11835791B2/embodiment-3
- source: US11835791B2
- example: Embodiment 3, tables 7, 8, 9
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 25.62), (32.845, 0), (32.9363, 25.9137).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.246 | air | S1 in the patent, stop |
| 2 | even asphere | 1.506 | 0.689 | 1.544 / 56.4 | R1 in the patent, element 1 |
| 3 | even asphere | 5.103 | 0.442 | air | R2 in the patent |
| 4 | even asphere | -4.537 | 0.22 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 5 | even asphere | -100 | 0.06 | air | R4 in the patent |
| 6 | even asphere | 3.918 | 0.807 | 1.544 / 56.4 | R5 in the patent, element 3 |
| 7 | even asphere | 18.015 | 0.206 | air | R6 in the patent |
| 8 | even asphere | -18.296 | 0.548 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | -5.917 | 0.06 | air | R8 in the patent |
| 10 | XY polynomial | 2.775 | 0.797 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | XY polynomial | 1.437 | 0.3 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.403 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.089656 | 6.1661E-03 | -2.3454E-03 | 1.2730E-02 | -1.7124E-02 | 0 | 0 | 0 |
| 3 | 9.9133 | -1.5946E-02 | -3.8610E-02 | 4.7544E-02 | -1.9777E-01 | 2.3719E-01 | -1.3071E-01 | 0 |
| 4 | 21.256 | -5.9496E-02 | -6.5007E-02 | 1.2290E-01 | -2.8271E-01 | 4.0640E-01 | -1.3153E-01 | 0 |
| 5 | 25 | -1.2317E-01 | 4.8870E-02 | -1.1985E-01 | 2.1096E-01 | -1.4571E-01 | 8.8526E-02 | 0 |
| 6 | -5.2443 | -9.7391E-02 | 8.9605E-02 | -1.6498E-01 | 1.7141E-01 | -1.1282E-01 | 3.4632E-02 | 0 |
| 7 | -9.667 | 8.2340E-02 | -2.8453E-01 | 3.9106E-01 | -3.6231E-01 | 2.0138E-01 | -6.3423E-02 | 8.7468E-03 |
| 8 | 10 | 2.4853E-01 | -3.9231E-01 | 2.9926E-01 | -1.4960E-01 | 3.0322E-02 | -4.4142E-04 | 0 |
| 9 | 1.7189 | 1.9888E-01 | -2.2013E-01 | 1.5378E-01 | -8.1035E-02 | 2.8744E-02 | -6.1062E-03 | 6.9507E-04 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | -3.2646E-05 |

| term | surface 10 | surface 11 |
|---|---|---|
| K | -3.1157 | -5.9424 |
| x^4 y^0 | -1.6172E-01 | -8.9374E-02 |
| x^2 y^2 | -3.2379E-01 | -1.7879E-01 |
| x^0 y^4 | -1.6228E-01 | -9.0136E-02 |
| x^6 y^0 | 4.2866E-03 | 3.5855E-02 |
| x^4 y^2 | 1.3397E-02 | 1.0802E-01 |
| x^2 y^4 | 1.3066E-02 | 1.0693E-01 |
| x^0 y^6 | 5.4209E-03 | 3.6970E-02 |
| x^8 y^0 | 5.1675E-02 | -1.2617E-02 |
| x^6 y^2 | 2.0669E-01 | -5.0571E-02 |
| x^4 y^4 | 3.1060E-01 | -7.5494E-02 |
| x^2 y^6 | 2.0590E-01 | -5.0244E-02 |
| x^0 y^8 | 5.1119E-02 | -1.3214E-02 |
| x^10 y^0 | -2.6784E-02 | 3.5792E-03 |
| x^8 y^2 | -1.3406E-01 | 1.7893E-02 |
| x^6 y^4 | -2.6807E-01 | 3.5751E-02 |
| x^4 y^6 | -2.6808E-01 | 3.5690E-02 |
| x^2 y^8 | -1.3367E-01 | 1.7871E-02 |
| x^0 y^10 | -2.6880E-02 | 3.6894E-03 |
| x^12 y^0 | 4.5205E-03 | -8.6582E-04 |
| x^10 y^2 | 2.7098E-02 | -5.1972E-03 |
| x^8 y^4 | 6.7793E-02 | -1.2996E-02 |
| x^6 y^6 | 9.0229E-02 | -1.7253E-02 |
| x^4 y^8 | 6.7896E-02 | -1.3043E-02 |
| x^2 y^10 | 2.7188E-02 | -5.1897E-03 |
| x^0 y^12 | 4.5608E-03 | -8.5293E-04 |
| x^14 y^0 | 5.4014E-04 | 1.7823E-04 |
| x^12 y^2 | 3.7853E-03 | 1.2479E-03 |
| x^10 y^4 | 1.1358E-02 | 3.7494E-03 |
| x^8 y^6 | 1.8919E-02 | 6.2318E-03 |
| x^6 y^8 | 1.8954E-02 | 6.2397E-03 |
| x^4 y^10 | 1.1336E-02 | 3.7534E-03 |
| x^2 y^12 | 3.7750E-03 | 1.2442E-03 |
| x^0 y^14 | 5.6670E-04 | 1.7300E-04 |
| x^16 y^0 | -3.2861E-04 | -2.7467E-05 |
| x^14 y^2 | -2.6254E-03 | -2.1991E-04 |
| x^12 y^4 | -9.1936E-03 | -7.6934E-04 |
| x^10 y^6 | -1.8394E-02 | -1.5418E-03 |
| x^8 y^8 | -2.2985E-02 | -1.9325E-03 |
| x^6 y^10 | -1.8388E-02 | -1.5308E-03 |
| x^4 y^12 | -9.2123E-03 | -7.6666E-04 |
| x^2 y^14 | -2.6370E-03 | -2.2290E-04 |
| x^0 y^16 | -3.2429E-04 | -2.8683E-05 |
| x^18 y^0 | 4.7674E-05 | 2.5609E-06 |
| x^16 y^2 | 4.2983E-04 | 2.3000E-05 |
| x^14 y^4 | 1.7190E-03 | 9.1986E-05 |
| x^12 y^6 | 4.0155E-03 | 2.1585E-04 |
| x^10 y^8 | 6.0215E-03 | 3.2259E-04 |
| x^8 y^10 | 6.0240E-03 | 3.2298E-04 |
| x^6 y^12 | 4.0035E-03 | 2.1626E-04 |
| x^4 y^14 | 1.7144E-03 | 9.1509E-05 |
| x^2 y^16 | 4.2614E-04 | 2.2728E-05 |
| x^0 y^18 | 4.3603E-05 | 3.0272E-06 |
| x^20 y^0 | -2.4058E-06 | -1.0282E-07 |
| x^18 y^2 | -2.4291E-05 | -1.0117E-06 |
| x^16 y^4 | -1.0952E-04 | -4.5955E-06 |
| x^14 y^6 | -2.9243E-04 | -1.2344E-05 |
| x^12 y^8 | -5.1019E-04 | -2.1448E-05 |
| x^10 y^10 | -6.1403E-04 | -2.5193E-05 |
| x^8 y^12 | -5.1210E-04 | -2.2144E-05 |
| x^6 y^14 | -2.8932E-04 | -1.2700E-05 |
| x^4 y^16 | -1.0489E-04 | -4.6911E-06 |
| x^2 y^18 | -2.4006E-05 | -4.7293E-07 |
| x^0 y^20 | -1.9975E-06 | -1.3059E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.663 | mm | 0.0293 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -6.907 | mm | 0.0553 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 8.982 | mm | 0.0719 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 12.471 | mm | 0.0998 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.715 | mm | 0.0457 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 25.62) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (32.845, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (32.9363, 25.9137) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.742 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.742.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.246 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -6.996), `f_element4` (calculated 12.63),
  `f_element5` (calculated -5.775): the focal lengths of this patent do not belong to the d line,
  although the table gives indices without naming another line. With the indices at 0.5461 µm,
  estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
