# Wide-angle lens with freeform surfaces, 7 elements, 1.8 mm, f/1.95

- lens: US12001080B2/embodiment-3
- source: US12001080B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.95
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
7 elements with 2 freeform surfaces (XY polynomials up to order 18) and 12 even aspheres. The focal
length is 1.8 mm at f/1.95, with a half field of 60 degrees toward the corner of the image. The free
form corrects the distortion of the rectangular image, so x, y and the diagonal are different.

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
- Entrance pupil diameter 0.923.
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.78), (53.65, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.673 | 0.737 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | 4.838 | 0.68 | air | R2 in the patent |
| 3 | even asphere | 2.032 | 0.369 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 4.747 | 0.15 | air | R4 in the patent |
| 5 | sphere | infinity | -0.037 | air | S1 in the patent, stop |
| 6 | even asphere | 3.815 | 0.798 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -3.955 | 0.042 | air | R6 in the patent |
| 8 | even asphere | -61.205 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 5.414 | 0.06 | air | R8 in the patent |
| 10 | even asphere | 4.854 | 0.598 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -11.635 | 0.337 | air | R10 in the patent |
| 12 | even asphere | -8.509 | 0.503 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -1.479 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 1.022 | 0.397 | 1.6032 / 28.29 | R13 in the patent, element 7 |
| 15 | even asphere | 0.682 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.377 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.7627 | 1.9135E-01 | -2.2936E-01 | 1.1887E+00 | -4.6139E+00 | 1.0333E+01 | -1.3843E+01 | 1.0256E+01 |
| 4 | 10 | 2.2833E-01 | 3.4140E-03 | -5.8567E-01 | 2.0336E+00 | -3.8903E+00 | 2.9422E+00 | 0 |
| 6 | 9.1197 | 1.7151E-01 | -1.3646E-01 | 7.5534E-02 | -5.4398E-02 | 4.3878E-02 | 0 | 0 |
| 7 | 10 | -2.5034E-01 | -2.7230E-01 | 3.1161E+00 | -2.0985E+01 | 7.6321E+01 | -1.5063E+02 | 1.6461E+02 |
| 8 | 10 | -2.1848E-01 | -1.7675E-01 | 1.7256E+00 | -1.5733E+01 | 5.6124E+01 | -9.7707E+01 | 8.8708E+01 |
| 9 | 5.9276 | -2.0499E-01 | 9.5439E-01 | -2.3278E+00 | 2.1779E+00 | 1.5887E+00 | -5.7542E+00 | 5.6059E+00 |
| 10 | -3.8639 | -3.4843E-01 | 9.2191E-01 | -1.4174E+00 | 1.6006E+00 | -1.8034E+00 | 2.0714E+00 | -1.7108E+00 |
| 11 | -10 | -8.0751E-02 | -8.1370E-02 | -2.7384E-01 | 1.2986E+00 | -2.5009E+00 | 2.8640E+00 | -1.9781E+00 |
| 12 | 10 | 3.9565E-01 | -8.6174E-01 | 1.7884E+00 | -3.0456E+00 | 3.5142E+00 | -2.6755E+00 | 1.2826E+00 |
| 13 | -0.35318 | 3.2312E-01 | -4.7165E-01 | 1.2784E+00 | -2.1633E+00 | 2.0685E+00 | -1.1897E+00 | 4.0876E-01 |
| 14 | -2.6793 | -2.5616E-01 | -4.2882E-02 | 3.3315E-01 | -4.4614E-01 | 3.0400E-01 | -1.1693E-01 | 2.5708E-02 |
| 15 | -2.2719 | -2.9825E-01 | 2.5792E-01 | -1.7048E-01 | 7.7880E-02 | -2.3743E-02 | 4.7167E-03 | -5.8490E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -3.5010E+00 | 2.8276E-01 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -9.4300E+01 | 2.2259E+01 |
| 8 | -4.0175E+01 | 7.1528E+00 |
| 9 | -2.5054E+00 | 4.3802E-01 |
| 10 | 7.8888E-01 | -1.5117E-01 |
| 11 | 7.5168E-01 | -1.1930E-01 |
| 12 | -3.5061E-01 | 4.1643E-02 |
| 13 | -7.6968E-02 | 6.1015E-03 |
| 14 | -3.0179E-03 | 1.4685E-04 |
| 15 | 4.1016E-05 | -1.2390E-06 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -25 | -4.3505 |
| x^4 y^0 | 8.9604E-02 | 3.5476E-01 |
| x^2 y^2 | 1.7945E-01 | 7.1162E-01 |
| x^0 y^4 | 8.9595E-02 | 3.5392E-01 |
| x^6 y^0 | -4.7060E-02 | -2.5992E-01 |
| x^4 y^2 | -1.4144E-01 | -7.8085E-01 |
| x^2 y^4 | -1.4129E-01 | -7.8109E-01 |
| x^0 y^6 | -4.7062E-02 | -2.5687E-01 |
| x^8 y^0 | 2.0516E-02 | 3.4558E-01 |
| x^6 y^2 | 8.2167E-02 | 1.3596E+00 |
| x^4 y^4 | 1.2319E-01 | 2.0450E+00 |
| x^2 y^6 | 8.1992E-02 | 1.3794E+00 |
| x^0 y^8 | 2.0557E-02 | 3.4404E-01 |
| x^10 y^0 | -6.5993E-03 | -4.0114E-01 |
| x^8 y^2 | -3.3011E-02 | -1.9587E+00 |
| x^6 y^4 | -6.5938E-02 | -3.9816E+00 |
| x^4 y^6 | -6.6033E-02 | -3.9152E+00 |
| x^2 y^8 | -3.2943E-02 | -2.0328E+00 |
| x^0 y^10 | -6.6139E-03 | -4.0239E-01 |
| x^12 y^0 | 1.4565E-03 | 5.0275E-01 |
| x^10 y^2 | 8.7383E-03 | 3.0024E+00 |
| x^8 y^4 | 2.1832E-02 | 7.6357E+00 |
| x^6 y^6 | 2.9123E-02 | 1.0112E+01 |
| x^4 y^8 | 2.1862E-02 | 7.4077E+00 |
| x^2 y^10 | 8.7293E-03 | 3.0968E+00 |
| x^0 y^12 | 1.4518E-03 | 4.9820E-01 |
| x^14 y^0 | -2.0527E-04 | -5.1749E-01 |
| x^12 y^2 | -1.4359E-03 | -3.6551E+00 |
| x^10 y^4 | -4.3132E-03 | -1.0969E+01 |
| x^8 y^6 | -7.1898E-03 | -1.8221E+01 |
| x^6 y^8 | -7.1848E-03 | -1.8289E+01 |
| x^4 y^10 | -4.3100E-03 | -1.0827E+01 |
| x^2 y^12 | -1.4416E-03 | -3.6553E+00 |
| x^0 y^14 | -2.0370E-04 | -5.1410E-01 |
| x^16 y^0 | 1.6586E-05 | 3.0925E-01 |
| x^14 y^2 | 1.3231E-04 | 2.4943E+00 |
| x^12 y^4 | 4.6536E-04 | 8.6685E+00 |
| x^10 y^6 | 9.3017E-04 | 1.6978E+01 |
| x^8 y^8 | 1.1606E-03 | 2.1582E+01 |
| x^6 y^10 | 9.2775E-04 | 1.7671E+01 |
| x^4 y^12 | 4.6528E-04 | 8.6396E+00 |
| x^2 y^14 | 1.3514E-04 | 2.4059E+00 |
| x^0 y^16 | 1.7103E-05 | 3.1868E-01 |
| x^18 y^0 | -5.8594E-07 | -7.5538E-02 |
| x^16 y^2 | -5.2200E-06 | -6.7953E-01 |
| x^14 y^4 | -2.1279E-05 | -2.7171E+00 |
| x^12 y^6 | -4.8579E-05 | -6.0687E+00 |
| x^10 y^8 | -7.4716E-05 | -9.1600E+00 |
| x^8 y^10 | -7.2863E-05 | -9.6585E+00 |
| x^6 y^12 | -4.8825E-05 | -6.4618E+00 |
| x^4 y^14 | -2.1925E-05 | -2.6955E+00 |
| x^2 y^16 | -5.4478E-06 | -6.2711E-01 |
| x^0 y^18 | -7.2391E-07 | -8.2939E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.047 | mm | 0.0244 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 5.054 | mm | 0.0404 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 3.689 | mm | 0.0295 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -7.233 | mm | 0.0579 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 6.352 | mm | 0.0508 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 3.198 | mm | 0.0256 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -6.053 | mm | 0.0484 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.78) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.65, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.101 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.101.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- Surface R1, x^4 y^4: the patent office's text misreads the number. 1.2319E-01 is what the page
  shows.
- The stop lies 0.037 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 5.099), `f_element4` (calculated -7.304): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
