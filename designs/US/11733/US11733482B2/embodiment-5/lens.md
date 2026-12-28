# Miniature camera lens with freeform surfaces, 6 elements, 4.26 mm, f/1.85

- lens: US11733482B2/embodiment-5
- source: US11733482B2
- example: Embodiment 5, tables 13, 14, 15
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 1.85
- half_field_deg: 41.035
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 16) and 10 even aspheres. The
focal length is 4.26 mm at f/1.85, with a half field of 41.035 degrees toward the corner of the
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
- Entrance pupil diameter 2.303.
- Fields, field angle in deg as (x, y): (0, 0), (0, 29.09), (36.74, 0), (34.849, 27.5743).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2.209 | 0.659 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | -115.191 | 0.021 | air | R2 in the patent |
| 3 | sphere | infinity | 0.039 | air | S1 in the patent, stop |
| 4 | even asphere | 5.117 | 0.27 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 5 | even asphere | 2.657 | 0.52 | air | R4 in the patent |
| 6 | even asphere | 92.585 | 0.35 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | 13.029 | 0.146 | air | R6 in the patent |
| 8 | even asphere | 3.464 | 0.3 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 3.022 | 0.244 | air | R8 in the patent |
| 10 | even asphere | 569.057 | 1.226 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -1.264 | 0.476 | air | R10 in the patent |
| 12 | XY polynomial | -12.415 | 0.45 | 1.5438 / 56.03 | R11 in the patent, element 6 |
| 13 | XY polynomial | 1.451 | 0.5 | air | R12 in the patent |
| 14 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R13 in the patent |
| 15 | sphere | infinity | 0.416 | air | R14 in the patent, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.41542 | 3.5335E-03 | -1.4834E-03 | -3.6259E-04 | -9.5564E-04 | -5.2525E-04 | 0 | 0 |
| 2 | 36.346 | 2.8710E-02 | -3.5416E-02 | 1.9659E-02 | -8.2542E-03 | 1.2574E-03 | 0 | 0 |
| 4 | 5.7121 | 1.0943E-02 | -2.7724E-02 | 3.6126E-02 | -2.2011E-02 | 8.0304E-03 | 0 | 0 |
| 5 | -2.3839 | -2.4421E-03 | 3.9253E-02 | -1.0528E-01 | 1.8219E-01 | -1.5250E-01 | 5.1859E-02 | 0 |
| 6 | 85 | -7.1320E-02 | 2.3552E-01 | -1.0391E+00 | 2.4523E+00 | -3.6343E+00 | 3.2565E+00 | -1.6264E+00 |
| 7 | 65.716 | -2.1269E-01 | 4.4404E-01 | -8.9703E-01 | 1.0497E+00 | -6.7649E-01 | 7.3084E-02 | 2.0729E-01 |
| 8 | -27.642 | -2.8958E-01 | 4.9263E-01 | -8.7267E-01 | 1.0813E+00 | -9.3735E-01 | 5.3058E-01 | -1.8188E-01 |
| 9 | -18.914 | -2.0752E-01 | 2.8625E-01 | -3.9900E-01 | 4.0215E-01 | -2.8741E-01 | 1.3891E-01 | -4.2500E-02 |
| 10 | 90 | -7.0062E-02 | 6.4941E-02 | -6.8870E-02 | 5.6452E-02 | -3.1974E-02 | 1.1864E-02 | -2.7017E-03 |
| 11 | -2.3363 | 1.0474E-02 | -5.3999E-02 | 5.6746E-02 | -3.8951E-02 | 1.7883E-02 | -4.9846E-03 | 8.0404E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 3.4719E-01 | 0 |
| 7 | -1.3582E-01 | 2.7913E-02 |
| 8 | 3.4374E-02 | -2.8071E-03 |
| 9 | 7.4003E-03 | -5.5808E-04 |
| 10 | 3.4036E-04 | -1.8159E-05 |
| 11 | -6.9227E-05 | 2.4668E-06 |

| term | surface 12 | surface 13 |
|---|---|---|
| K | -11.256 | -6.5449 |
| x^4 y^0 | -5.9224E-02 | -3.9049E-02 |
| x^2 y^2 | -1.1832E-01 | -7.7312E-02 |
| x^0 y^4 | -5.9421E-02 | -3.8934E-02 |
| x^6 y^0 | 1.1234E-02 | 9.5660E-03 |
| x^4 y^2 | 3.3765E-02 | 2.8655E-02 |
| x^2 y^4 | 3.3729E-02 | 2.8529E-02 |
| x^0 y^6 | 1.1240E-02 | 9.5334E-03 |
| x^8 y^0 | -1.1737E-04 | -1.6849E-03 |
| x^6 y^2 | -4.8263E-04 | -6.7327E-03 |
| x^4 y^4 | -7.1680E-04 | -1.0113E-02 |
| x^2 y^6 | -4.9020E-04 | -6.7406E-03 |
| x^0 y^8 | -1.2159E-04 | -1.6953E-03 |
| x^10 y^0 | -1.8623E-04 | 1.6723E-04 |
| x^8 y^2 | -9.3353E-04 | 8.3633E-04 |
| x^6 y^4 | -1.8664E-03 | 1.6752E-03 |
| x^4 y^6 | -1.8649E-03 | 1.6725E-03 |
| x^2 y^8 | -9.3306E-04 | 8.3695E-04 |
| x^0 y^10 | -1.8649E-04 | 1.6767E-04 |
| x^12 y^0 | 2.4730E-05 | -8.8104E-06 |
| x^10 y^2 | 1.4819E-04 | -5.2921E-05 |
| x^8 y^4 | 3.7047E-04 | -1.3213E-04 |
| x^6 y^6 | 4.9418E-04 | -1.7616E-04 |
| x^4 y^8 | 3.7101E-04 | -1.3175E-04 |
| x^2 y^10 | 1.4840E-04 | -5.3014E-05 |
| x^0 y^12 | 2.4890E-05 | -8.7558E-06 |
| x^14 y^0 | -1.3431E-06 | 1.7150E-07 |
| x^12 y^2 | -9.4141E-06 | 1.1925E-06 |
| x^10 y^4 | -2.8226E-05 | 3.5784E-06 |
| x^8 y^6 | -4.7047E-05 | 5.9114E-06 |
| x^6 y^8 | -4.7055E-05 | 6.0492E-06 |
| x^4 y^10 | -2.8169E-05 | 3.5526E-06 |
| x^2 y^12 | -9.4042E-06 | 1.1889E-06 |
| x^0 y^14 | -1.3488E-06 | 1.6760E-07 |
| x^16 y^0 | 2.7664E-08 | 1.7583E-09 |
| x^14 y^2 | 2.2344E-07 | 1.2668E-08 |
| x^12 y^4 | 7.8590E-07 | 4.2256E-08 |
| x^10 y^6 | 1.5651E-06 | 8.2841E-08 |
| x^8 y^8 | 1.9505E-06 | 1.0908E-07 |
| x^6 y^10 | 1.5575E-06 | 8.4124E-08 |
| x^4 y^12 | 7.8230E-07 | 2.4925E-08 |
| x^2 y^14 | 2.1848E-07 | 2.9142E-08 |
| x^0 y^16 | 2.6853E-08 | 1.6463E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.972 | mm | 0.0318 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -8.404 | mm | 0.0672 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -27.778 | mm | 0.222 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -47.617 | mm | 0.381 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 2.309 | mm | 0.0185 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.352 | mm | 0.0188 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 29.09) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (36.74, 0) deg | 3.2 | mm | 0.064 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (34.849, 27.5743) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful values** `f_element2` (calculated -8.505), `f_element4` (calculated -48.02): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.5461 µm, estimated from the Abbe numbers, all of these
  agree.
- **Doubtful value** `ih_d`: printed 4, calculated 3.744. The printed diagonal field, 82.07 degrees,
  is that of embodiment 4. The printed fields in x and y give about 85.9 degrees, and there the
  height is 4.05 mm.
- A second AI compared the numbers with the source. What it found is corrected here: the polynomial
  order in the description.
