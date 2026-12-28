# Wide-angle lens with freeform surfaces, 7 elements, 2.367 mm, f/1.98

- lens: US12339520B2/embodiment-1
- source: US12339520B2
- example: Embodiment 1, tables 1, 2, 3
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.367
- f_number: 1.98
- half_field_deg: 59.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Changzhou AAC Raytech Optronics Co., Ltd., from the patent "Camera optical
lens". It has 7 elements with 2 freeform surfaces (XY polynomials up to order 16) and 12 even
aspheres. The focal length is 2.367 mm at f/1.98, with a half field of 59.8 degrees toward the
corner of the image. The free form corrects the distortion of the rectangular image, so x, y and the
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
- Stop: surface 8.
- Entrance pupil diameter 1.204.
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.95), (53.05, 0), (53.9856, 45.8303).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | S1 in the patent |
| 2 | even asphere | 3.994 | 0.246 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 3 | even asphere | 1.284 | 0.289 | air | R2 in the patent |
| 4 | even asphere | 2.36 | 0.322 | 1.6359 / 23.82 | R3 in the patent, element 2 |
| 5 | even asphere | 4.452 | 0.219 | air | R4 in the patent |
| 6 | even asphere | 3.439 | 0.369 | 1.5661 / 37.71 | R5 in the patent, element 3 |
| 7 | even asphere | 19.884 | 0.055 | air | R6 in the patent |
| 8 | sphere | 21.067 | 0.036 | air | S2 in the patent, stop |
| 9 | even asphere | 6.814 | 0.689 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 10 | even asphere | -2.598 | 0.244 | air | R8 in the patent |
| 11 | even asphere | -1.679 | 0.244 | 1.6701 / 19.39 | R9 in the patent, element 5 |
| 12 | even asphere | -2.411 | 0.31 | air | R10 in the patent |
| 13 | even asphere | -42.188 | 1.122 | 1.8061 / 40.9 | R11 in the patent, element 6 |
| 14 | even asphere | -1.467 | 0.035 | air | R12 in the patent |
| 15 | XY polynomial | 13.318 | 0.816 | 1.661 / 20.53 | R13 in the patent, element 7 |
| 16 | XY polynomial | 1.284 | 0.9 | air | R14 in the patent |
| 17 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 18 | sphere | infinity | 0.05 | air | R16 in the patent, to the image |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.1199 | 1.6459E-02 | -6.6702E-03 | 2.0361E-03 | 1.0577E-04 | -1.2736E-04 | -2.9324E-05 | 1.1909E-05 |
| 3 | -0.3909 | -2.2126E-02 | -7.7473E-03 | 2.0181E-02 | -1.3540E-03 | -3.1288E-03 | -5.0172E-04 | 4.2521E-04 |
| 4 | -3.2924 | 2.2609E-02 | 1.5861E-01 | -4.6376E-02 | -2.9774E-03 | 6.6051E-03 | 1.2359E-03 | -1.2712E-02 |
| 5 | 10.184 | 1.4557E-01 | 2.7400E-01 | -5.5020E-02 | -4.0625E-02 | 1.8934E-01 | 4.9710E-02 | -3.1263E-01 |
| 6 | -28.493 | 1.8453E-01 | 4.8944E-02 | -4.5884E-01 | 6.8251E-01 | -7.9694E-02 | -1.0723E+00 | 8.6775E-01 |
| 7 | 169.14 | 3.7165E-02 | -1.4146E-01 | 2.8642E-01 | -6.9572E-01 | 7.9166E-01 | -7.1400E-01 | 7.3122E-01 |
| 9 | 58.992 | 2.3562E-02 | -1.9964E-02 | -1.5178E-01 | 8.1961E-02 | -2.4359E-02 | -4.1824E-02 | -8.2552E-02 |
| 10 | 4.076 | -3.7358E-02 | -9.3656E-02 | 3.1213E-02 | -9.4229E-02 | -9.5219E-03 | 1.7830E-03 | 5.5669E-02 |
| 11 | 1.8838 | -4.2078E-02 | 9.7755E-03 | 9.0700E-03 | 9.4285E-02 | -1.3742E-01 | -1.8300E-01 | 2.5464E-01 |
| 12 | 1.3056 | -5.4090E-02 | 8.0048E-02 | 1.0112E-02 | -5.3447E-03 | 2.4568E-03 | -3.9504E-03 | 8.5147E-04 |
| 13 | 103.82 | -1.9014E-02 | 9.2844E-03 | -1.4899E-03 | -2.9127E-04 | 2.3861E-04 | -7.3826E-05 | 7.8270E-06 |
| 14 | -4.892 | -7.2941E-02 | 3.0980E-02 | -5.6818E-03 | 6.9461E-04 | -6.1049E-05 | -9.2216E-08 | -3.7919E-08 |

| term | surface 15 | surface 16 |
|---|---|---|
| K | 34.7 | -5.45 |
| x^2 y^0 | 1.5749E-05 | -1.8461E-04 |
| x^0 y^2 | -9.8554E-05 | -4.5424E-05 |
| x^4 y^0 | -1.1338E-01 | -5.6764E-02 |
| x^2 y^2 | -2.2596E-01 | -1.1355E-01 |
| x^0 y^4 | -1.1357E-01 | -5.6774E-02 |
| x^6 y^0 | -1.0936E-03 | 1.3483E-02 |
| x^4 y^2 | -3.2675E-03 | 4.0526E-02 |
| x^2 y^4 | -3.4108E-03 | 4.0483E-02 |
| x^0 y^6 | -1.0447E-03 | 1.3489E-02 |
| x^8 y^0 | 2.0612E-02 | -1.7638E-03 |
| x^6 y^2 | 8.2419E-02 | -7.0476E-03 |
| x^4 y^4 | 1.2368E-01 | -1.0568E-02 |
| x^2 y^6 | 8.2420E-02 | -7.0601E-03 |
| x^0 y^8 | 2.0626E-02 | -1.7622E-03 |
| x^10 y^0 | -6.9470E-03 | 1.0024E-04 |
| x^8 y^2 | -3.4742E-02 | 5.0098E-04 |
| x^6 y^4 | -6.9478E-02 | 1.0029E-03 |
| x^4 y^6 | -6.9484E-02 | 1.0021E-03 |
| x^2 y^8 | -3.4735E-02 | 5.0054E-04 |
| x^0 y^10 | -6.9438E-03 | 1.0029E-04 |
| x^12 y^0 | 2.5745E-04 | -6.1885E-07 |
| x^10 y^2 | 1.5435E-03 | -3.7624E-06 |
| x^8 y^4 | 3.8609E-03 | -9.3849E-06 |
| x^6 y^6 | 5.1469E-03 | -1.2509E-05 |
| x^4 y^8 | 3.8568E-03 | -9.3729E-06 |
| x^2 y^10 | 1.5450E-03 | -3.7392E-06 |
| x^0 y^12 | 2.5864E-04 | -6.2286E-07 |
| x^14 y^0 | 1.9406E-04 | -1.8770E-07 |
| x^12 y^2 | 1.3583E-03 | -1.3189E-06 |
| x^10 y^4 | 4.0757E-03 | -3.9600E-06 |
| x^8 y^6 | 6.7945E-03 | -6.6046E-06 |
| x^6 y^8 | 6.7909E-03 | -6.5955E-06 |
| x^4 y^10 | 4.0744E-03 | -3.9496E-06 |
| x^2 y^12 | 1.3583E-03 | -1.3106E-06 |
| x^0 y^14 | 1.9470E-04 | -1.8810E-07 |
| x^16 y^0 | -2.2509E-05 | 6.2734E-09 |
| x^14 y^2 | -1.8000E-04 | 5.0111E-08 |
| x^12 y^4 | -6.2972E-04 | 1.7566E-07 |
| x^10 y^6 | -1.2589E-03 | 3.5101E-07 |
| x^8 y^8 | -1.5740E-03 | 4.3786E-07 |
| x^6 y^10 | -1.2605E-03 | 3.5328E-07 |
| x^4 y^12 | -6.2998E-04 | 1.7599E-07 |
| x^2 y^14 | -1.7995E-04 | 4.9904E-08 |
| x^0 y^16 | -2.2893E-05 | 6.2872E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.367 | mm | 0.00947 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.578 | mm | 0.0286 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 7.396 | mm | 0.0592 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 7.25 | mm | 0.058 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.536 | mm | 0.0283 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -9.436 | mm | 0.0755 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.854 | mm | 0.0148 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.191 | mm | 0.0175 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.95) deg | 2.4305 | mm | 0.0486 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.05, 0) deg | 3.248 | mm | 0.065 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (53.9856, 45.8303) deg | 4.057 | mm | 0.0811 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.16 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.156.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent says that the d line is green light of 550 nm. The Abbe numbers are for the usual d
  line, 587.6 nm, which is used here.
- The table puts the stop at 0.000 from surface 2. The rays only reach the printed image heights if
  the stop is where it is given here, between lenses 3 and 4.
- **Doubtful values** `f_element5` (calculated -9.527), `f_element7` (calculated -2.211): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source. What it found is corrected here: notes.
