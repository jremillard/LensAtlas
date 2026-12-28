# Wide-angle lens with freeform surfaces, 7 elements, 2.374 mm, f/1.97

- lens: US12339520B2/embodiment-3
- source: US12339520B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.374
- f_number: 1.97
- half_field_deg: 59.8
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Changzhou AAC Raytech Optronics Co., Ltd., from the patent "Camera optical
lens". It has 7 elements with 2 freeform surfaces (XY polynomials up to order 16) and 12 even
aspheres. The focal length is 2.374 mm at f/1.97, with a half field of 59.8 degrees toward the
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
- Entrance pupil diameter 1.203.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.4), (53.05, 0), (53.9635, 45.8718).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | S1 in the patent |
| 2 | even asphere | 3.987 | 0.244 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 3 | even asphere | 1.283 | 0.286 | air | R2 in the patent |
| 4 | even asphere | 2.357 | 0.322 | 1.6359 / 23.82 | R3 in the patent, element 2 |
| 5 | even asphere | 4.446 | 0.218 | air | R4 in the patent |
| 6 | even asphere | 3.426 | 0.369 | 1.5661 / 37.71 | R5 in the patent, element 3 |
| 7 | even asphere | 19.89 | 0.055 | air | R6 in the patent |
| 8 | sphere | infinity | 0.036 | air | S2 in the patent, stop |
| 9 | even asphere | 6.806 | 0.688 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 10 | even asphere | -2.594 | 0.245 | air | R8 in the patent |
| 11 | even asphere | -1.676 | 0.241 | 1.67 / 19.39 | R9 in the patent, element 5 |
| 12 | even asphere | -2.409 | 0.314 | air | R10 in the patent |
| 13 | even asphere | -42.316 | 1.122 | 1.8061 / 40.9 | R11 in the patent, element 6 |
| 14 | even asphere | -1.465 | 0.035 | air | R12 in the patent |
| 15 | XY polynomial | 13.306 | 0.815 | 1.661 / 20.53 | R13 in the patent, element 7 |
| 16 | XY polynomial | 1.279 | 0.903 | air | R14 in the patent |
| 17 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 18 | sphere | infinity | 0.05 | air | R16 in the patent, to the image |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.1154 | 1.6533E-02 | -6.7170E-03 | 2.0555E-03 | 1.0763E-04 | -1.2906E-04 | -2.9848E-05 | 1.2122E-05 |
| 3 | -0.38963 | -2.2251E-02 | -7.6981E-03 | 2.0416E-02 | -1.3576E-03 | -3.1738E-03 | -5.1846E-04 | 4.3157E-04 |
| 4 | -3.3077 | 2.2729E-02 | 1.5968E-01 | -4.6796E-02 | -3.0093E-03 | 6.7197E-03 | 1.2531E-03 | -1.2970E-02 |
| 5 | 10.212 | 1.4601E-01 | 2.7608E-01 | -5.5164E-02 | -4.0747E-02 | 1.9252E-01 | 5.1031E-02 | -3.1824E-01 |
| 6 | -28.509 | 1.8515E-01 | 4.9105E-02 | -4.6307E-01 | 6.9104E-01 | -8.0353E-02 | -1.0913E+00 | 8.8421E-01 |
| 7 | 184.94 | 3.7342E-02 | -1.4237E-01 | 2.8864E-01 | -7.0465E-01 | 8.0057E-01 | -7.2908E-01 | 7.4914E-01 |
| 9 | 58.851 | 2.3428E-02 | -1.9863E-02 | -1.5218E-01 | 8.5551E-02 | -2.0820E-02 | -4.0557E-02 | -9.2996E-02 |
| 10 | 4.0684 | -3.7392E-02 | -9.4056E-02 | 3.1730E-02 | -9.5278E-02 | -9.8049E-03 | 1.6804E-03 | 5.7276E-02 |
| 11 | 1.884 | -4.2227E-02 | 9.5166E-03 | 8.4817E-03 | 9.4767E-02 | -1.3989E-01 | -1.8626E-01 | 2.6023E-01 |
| 12 | 1.3068 | -5.4335E-02 | 8.0567E-02 | 1.0208E-02 | -5.4086E-03 | 2.4934E-03 | -4.0169E-03 | 8.7193E-04 |
| 13 | 49.107 | -1.9069E-02 | 9.3443E-03 | -1.5055E-03 | -2.9443E-04 | 2.4234E-04 | -7.5066E-05 | 7.9907E-06 |
| 14 | -4.8805 | -7.3249E-02 | 3.1152E-02 | -5.7384E-03 | 7.0266E-04 | -6.1932E-05 | -8.7377E-08 | -3.6904E-08 |

| term | surface 15 | surface 16 |
|---|---|---|
| K | 34.7 | -5.4 |
| x^2 y^0 | -7.4898E-04 | -2.5276E-04 |
| x^0 y^2 | -8.2273E-04 | -2.1813E-04 |
| x^4 y^0 | -1.1399E-01 | -5.7029E-02 |
| x^2 y^2 | -2.2632E-01 | -1.1376E-01 |
| x^0 y^4 | -1.1437E-01 | -5.7123E-02 |
| x^6 y^0 | -1.0496E-03 | 1.3570E-02 |
| x^4 y^2 | -3.3336E-03 | 4.0826E-02 |
| x^2 y^4 | -3.4155E-03 | 4.0764E-02 |
| x^0 y^6 | -9.9293E-04 | 1.3546E-02 |
| x^8 y^0 | 2.0811E-02 | -1.7797E-03 |
| x^6 y^2 | 8.3185E-02 | -7.1142E-03 |
| x^4 y^4 | 1.2477E-01 | -1.0664E-02 |
| x^2 y^6 | 8.3209E-02 | -7.1232E-03 |
| x^0 y^8 | 2.0834E-02 | -1.7818E-03 |
| x^10 y^0 | -7.0311E-03 | 1.0143E-04 |
| x^8 y^2 | -3.5175E-02 | 5.0681E-04 |
| x^6 y^4 | -7.0315E-02 | 1.0147E-03 |
| x^4 y^6 | -7.0330E-02 | 1.0138E-03 |
| x^2 y^8 | -3.5161E-02 | 5.0662E-04 |
| x^0 y^10 | -7.0231E-03 | 1.0135E-04 |
| x^12 y^0 | 2.6106E-04 | -6.2727E-07 |
| x^10 y^2 | 1.5647E-03 | -3.8423E-06 |
| x^8 y^4 | 3.9177E-03 | -9.5267E-06 |
| x^6 y^6 | 5.2233E-03 | -1.2747E-05 |
| x^4 y^8 | 3.9091E-03 | -9.5384E-06 |
| x^2 y^10 | 1.5658E-03 | -3.8107E-06 |
| x^0 y^12 | 2.6329E-04 | -6.0165E-07 |
| x^14 y^0 | 1.9742E-04 | -1.9026E-07 |
| x^12 y^2 | 1.3815E-03 | -1.3429E-06 |
| x^10 y^4 | 4.1476E-03 | -4.0262E-06 |
| x^8 y^6 | 6.9144E-03 | -6.7192E-06 |
| x^6 y^8 | 6.9067E-03 | -6.7094E-06 |
| x^4 y^10 | 4.1433E-03 | -4.0144E-06 |
| x^2 y^12 | 1.3823E-03 | -1.3321E-06 |
| x^0 y^14 | 1.9780E-04 | -1.7958E-07 |
| x^16 y^0 | -2.2939E-05 | 6.6132E-09 |
| x^14 y^2 | -1.8368E-04 | 5.1362E-08 |
| x^12 y^4 | -6.4270E-04 | 1.7995E-07 |
| x^10 y^6 | -1.2836E-03 | 3.5763E-07 |
| x^8 y^8 | -1.6055E-03 | 4.4760E-07 |
| x^6 y^10 | -1.2867E-03 | 3.6179E-07 |
| x^4 y^12 | -6.4314E-04 | 1.8277E-07 |
| x^2 y^14 | -1.8300E-04 | 5.4087E-08 |
| x^0 y^16 | -2.3253E-05 | 9.7159E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.374 | mm | 0.0095 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.576 | mm | 0.0286 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 7.385 | mm | 0.0591 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 7.217 | mm | 0.0577 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.531 | mm | 0.0282 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -9.398 | mm | 0.0752 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.852 | mm | 0.0148 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.176 | mm | 0.0174 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.4) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.05, 0) deg | 3.2 | mm | 0.064 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (53.9635, 45.8718) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.15 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.153.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent says that the d line is green light of 550 nm. The Abbe numbers are for the usual d
  line, 587.6 nm, which is used here.
- The table puts the stop at 0.000 from surface 2. The rays only reach the printed image heights if
  the stop is where it is given here, between lenses 3 and 4.
- **Doubtful value** `f_element7` (calculated -2.196): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.555 µm, estimated from the Abbe numbers, all of these agree.
- **Doubtful value** `ih_y`: printed 2.4, calculated 2.45. No misprint was found that explains it.
- A second AI compared the numbers with the source. What it found is corrected here: notes.
