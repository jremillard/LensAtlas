# Wide-angle lens with freeform surfaces, 7 elements, 2.279 mm, f/1.8

- lens: US12339520B2/embodiment-2
- source: US12339520B2
- example: Embodiment 2, tables 4, 5, 6
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.279
- f_number: 1.8
- half_field_deg: 60.2
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Changzhou AAC Raytech Optronics Co., Ltd., from the patent "Camera optical
lens". It has 7 elements with 2 freeform surfaces (XY polynomials up to order 16) and 12 even
aspheres. The focal length is 2.279 mm at f/1.8, with a half field of 60.2 degrees toward the corner
of the image. The free form corrects the distortion of the rectangular image, so x, y and the
diagonal are different.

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
- Entrance pupil diameter 1.264.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.65), (53.4, 0), (54.4238, 46.2919).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.493 | air | S1 in the patent, stop |
| 2 | even asphere | 7.625 | 0.421 | 1.5308 / 55.79 | R1 in the patent, element 1 |
| 3 | even asphere | 1.355 | 0.273 | air | R2 in the patent |
| 4 | even asphere | 2.579 | 0.305 | 1.6359 / 23.82 | R3 in the patent, element 2 |
| 5 | even asphere | 5.449 | 0.264 | air | R4 in the patent |
| 6 | even asphere | 4.035 | 0.369 | 1.5835 / 30.27 | R5 in the patent, element 3 |
| 7 | even asphere | 32.394 | 0.112 | air | R6 in the patent |
| 8 | sphere | infinity | 0.004 | air | S2 in the patent |
| 9 | even asphere | 5.655 | 0.758 | 1.5308 / 55.79 | R7 in the patent, element 4 |
| 10 | even asphere | -2.597 | 0.073 | air | R8 in the patent |
| 11 | even asphere | -2.431 | 0.232 | 1.64 / 23.54 | R9 in the patent, element 5 |
| 12 | even asphere | -4.62 | 0.162 | air | R10 in the patent |
| 13 | sphere | infinity | 0.23 | air | S3 in the patent |
| 14 | even asphere | 26.622 | 1.252 | 1.5346 / 55.69 | R11 in the patent, element 6 |
| 15 | even asphere | -1.017 | 0.03 | air | R12 in the patent |
| 16 | XY polynomial | 30.3 | 0.819 | 1.6153 / 25.94 | R13 in the patent, element 7 |
| 17 | XY polynomial | 0.957 | 0.985 | air | R14 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 19 | sphere | infinity | 0.05 | air | R16 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 2 | 5.178 | 0 | 3.1865E-02 | -9.2215E-03 | 2.0457E-03 | 1.1754E-04 | -4.5172E-05 | -9.9049E-07 |
| 3 | -0.12844 | 0 | -1.7174E-02 | 8.3527E-03 | 1.4241E-02 | -1.5789E-02 | -4.6014E-03 | -8.1886E-04 |
| 4 | -1.6827 | 0 | 1.9704E-02 | 1.4714E-01 | -1.4415E-02 | -4.0924E-02 | 3.7442E-03 | 8.7346E-03 |
| 5 | -89.003 | 5.7470E-03 | 2.1538E-01 | 2.0207E-01 | -6.1476E-02 | 1.8092E-02 | 9.9421E-02 | -6.1118E-02 |
| 6 | -21.691 | 0 | 1.6599E-01 | 7.5536E-02 | -3.4678E-01 | 4.7658E-01 | 9.4979E-02 | -1.0392E+00 |
| 7 | 958.99 | 0 | 1.2206E-01 | -1.5712E-01 | 3.2151E-01 | -2.4059E-01 | -2.3952E-01 | -3.4873E-01 |
| 9 | 22.238 | 0 | 1.0461E-01 | -1.3434E-01 | 3.0104E-01 | -3.2415E-01 | -5.2929E-01 | 1.4047E+00 |
| 10 | 5.0488 | 0 | -5.1649E-02 | -2.8291E-01 | 3.5048E-01 | 6.0689E-02 | -1.1861E+00 | 1.8207E+00 |
| 11 | 4.4892 | 0 | -8.5282E-02 | -1.4468E-01 | 2.4049E-01 | -3.3503E-01 | 8.8411E-02 | 4.5305E-01 |
| 12 | 3.4876 | 0 | -3.3532E-02 | 3.8814E-02 | 1.6074E-02 | -9.1492E-03 | -2.8298E-03 | 9.1480E-03 |
| 14 | -6608.8 | 1.6574E-03 | 7.8884E-03 | -3.2120E-02 | 2.2810E-02 | -4.2552E-03 | -2.0158E-03 | 1.1317E-03 |
| 15 | -3.8261 | -3.4443E-02 | -6.2593E-02 | 2.8952E-02 | -1.2462E-02 | 1.0937E-03 | 2.8388E-03 | -1.0818E-03 |

| surface | A16 | A18 |
|---|---|---|
| 2 | 1.5432E-06 | -6.8577E-08 |
| 3 | 1.2399E-03 | -1.3084E-04 |
| 4 | -5.4288E-03 | 0 |
| 5 | -6.0158E-02 | 0 |
| 6 | 7.8597E-01 | -4.2342E-02 |
| 7 | 1.1508E+00 | -6.0136E-02 |
| 9 | -8.6503E-01 | 3.3915E-02 |
| 10 | -8.2817E-01 | 2.5156E-03 |
| 11 | -3.1530E-01 | 1.1988E-02 |
| 12 | -4.1833E-03 | -2.8149E-05 |
| 14 | -1.7332E-04 | 0 |
| 15 | 1.0948E-04 | 0 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -839850 | -4.6817 |
| x^2 y^0 | 3.7245E-02 | -4.2620E-02 |
| x^0 y^2 | 3.5453E-02 | -4.7142E-02 |
| x^4 y^0 | -6.3632E-02 | -2.9631E-02 |
| x^2 y^2 | -1.2237E-01 | -5.4017E-02 |
| x^0 y^4 | -6.0538E-02 | -2.2870E-02 |
| x^6 y^0 | -1.1995E-02 | 5.5627E-03 |
| x^4 y^2 | -4.4189E-02 | 1.2956E-02 |
| x^2 y^4 | -4.0250E-02 | 9.9128E-03 |
| x^0 y^6 | -1.4045E-02 | 6.9676E-05 |
| x^8 y^0 | 1.1528E-02 | -6.3014E-04 |
| x^6 y^2 | 5.1979E-02 | -1.7570E-03 |
| x^4 y^4 | 7.7234E-02 | 4.1361E-03 |
| x^2 y^6 | 4.3900E-02 | -2.2450E-03 |
| x^0 y^8 | 1.2082E-02 | 2.1676E-03 |
| x^10 y^0 | -2.9086E-03 | 9.2728E-06 |
| x^8 y^2 | -1.5662E-02 | -4.2751E-06 |
| x^6 y^4 | -2.1429E-02 | -1.9349E-03 |
| x^4 y^6 | -3.0736E-02 | -2.5820E-03 |
| x^2 y^8 | -1.2205E-02 | 7.7834E-04 |
| x^0 y^10 | -2.3372E-03 | -7.5439E-04 |
| x^12 y^0 | 2.7178E-04 | 6.5043E-06 |
| x^10 y^2 | 2.0088E-04 | 3.0693E-06 |
| x^8 y^4 | -2.7884E-03 | 3.6864E-04 |
| x^6 y^6 | -6.6426E-03 | 7.7159E-04 |
| x^4 y^8 | 4.9468E-03 | 3.5422E-04 |
| x^2 y^10 | 1.6608E-04 | -2.1089E-04 |
| x^0 y^12 | -2.5496E-04 | 1.0206E-04 |
| x^14 y^0 | -1.3443E-05 | -8.0958E-07 |
| x^12 y^2 | 6.3140E-04 | 2.1431E-06 |
| x^10 y^4 | 1.6520E-03 | -3.4437E-05 |
| x^8 y^6 | 6.0675E-03 | -8.4718E-05 |
| x^6 y^8 | 6.7909E-03 | -6.5955E-06 |
| x^4 y^10 | 4.0744E-03 | -3.9496E-06 |
| x^2 y^12 | 3.6864E-04 | 2.8142E-05 |
| x^0 y^14 | 9.8542E-05 | -5.2346E-06 |
| x^16 y^0 | 2.0804E-06 | 3.0277E-08 |
| x^14 y^2 | -7.6555E-05 | -1.8549E-07 |
| x^12 y^4 | -1.3369E-04 | 1.1953E-06 |
| x^10 y^6 | -7.6390E-04 | 3.5020E-06 |
| x^8 y^8 | -7.2326E-04 | 5.0789E-06 |
| x^6 y^10 | -1.5780E-04 | 3.0307E-06 |
| x^4 y^12 | -8.1200E-05 | -1.6036E-06 |
| x^2 y^14 | 3.5599E-05 | -1.3499E-06 |
| x^0 y^16 | -3.5488E-06 | -1.4567E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.279 | mm | 0.00912 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.167 | mm | 0.0253 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 7.734 | mm | 0.0619 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 7.814 | mm | 0.0625 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.452 | mm | 0.0276 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.302 | mm | 0.0664 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.736 | mm | 0.0139 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -1.976 | mm | 0.0158 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.65) deg | 2.4305 | mm | 0.0486 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.4, 0) deg | 3.248 | mm | 0.065 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.4238, 46.2919) deg | 4.057 | mm | 0.0811 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.55 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.549.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent says that the d line is green light of 550 nm. The Abbe numbers are for the usual d
  line, 587.6 nm, which is used here.
- Table 6 repeats four values of embodiment 1 (table 3): x^6 y^8 and x^4 y^10 of R13 and R14. They
  are probably misprints, but the right ones are not known, so the printed ones were kept.
- **Doubtful value** `f_element2` (calculated 7.797): the focal lengths of this patent do not belong
  to the d line, although the table gives indices without naming another line. With the indices at
  0.555 µm, estimated from the Abbe numbers, all of these agree.
- **Doubtful value** `ih_d`: with the printed numbers the chief ray cannot be traced to the full
  field; it is lost at 79% of it. The four repeated values named above may be the cause.
- A second AI compared the numbers with the source. What it found is corrected here: notes.
