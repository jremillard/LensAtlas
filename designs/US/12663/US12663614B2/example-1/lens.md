# Wide-angle lens, 6 elements, 4.303 mm

- lens: US12663614B2/example-1
- source: US12663614B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.303
- f_number: 2.25
- half_field_deg: 50.01
- wavelength_um: 0.555
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.303 mm, with a half field of 50.01
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.014 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.2396 | 0.3753 | 1.546 / 56.241 | element 1, asphere |
| 2 | -4.4483 | 0.05 | air | asphere |
| 3 | 2.2768 | 0.3054 | 1.619 / 25.9402 | element 2, asphere |
| 4 | 1.9091 | 0.3104 | air | asphere |
| 5 | infinity | 0.2049 | air | stop |
| 6 | 11.4563 | 0.6556 | 1.546 / 56.241 | element 3, asphere |
| 7 | -3.2842 | 0.3742 | air | asphere |
| 8 | -2.603 | 0.45 | 1.6773 / 19.2373 | element 4, asphere |
| 9 | -6.8792 | 0.5317 | air | asphere |
| 10 | 132.9675 | 0.8344 | 1.546 / 56.241 | element 5, asphere |
| 11 | -2.2669 | 0.7245 | air | asphere |
| 12 | 2.0456 | 0.64 | 1.5369 / 55.6518 | element 6, asphere |
| 13 | 1.0556 | 0.6276 | air | asphere |
| 14 | infinity | 0.21 | 1.5183 / 64.1973 |  |
| 15 | infinity | 0.6362 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -24.99 | 9.832E-02 | -6.866E-02 | 4.654E-02 | 5.972E-02 | -3.018E-01 | 5.784E-01 | -6.804E-01 |
| 2 | -56.1 | 2.811E-01 | -8.944E-01 | 2.631E+00 | -5.986E+00 | 1.029E+01 | -1.325E+01 | 1.275E+01 |
| 3 | -4.792 | 2.174E-01 | -1.089E+00 | 4.861E+00 | -1.877E+01 | 5.765E+01 | -1.348E+02 | 2.356E+02 |
| 4 | -2.878 | -1.456E-01 | 2.031E+00 | -2.563E+01 | 2.147E+02 | -1.22E+03 | 4.854E+03 | -1.384E+04 |
| 6 | 14.98 | -6.067E-02 | 9.494E-01 | -1.133E+01 | 8.332E+01 | -4.077E+02 | 1.385E+03 | -3.353E+03 |
| 7 | 5.945 | 4.13E-02 | -1.421E+00 | 1.305E+01 | -7.529E+01 | 2.91E+02 | -7.845E+02 | 1.512E+03 |
| 8 | 0.41728 | -1.2526E-01 | 2.5403E-02 | -3.7442E-02 | 6.8485E-02 | -3.9811E-02 | 8.6156E-03 | 0 |
| 9 | -52.17 | -1.0374E-01 | 3.0336E-02 | -1.4304E-02 | 1.1445E-02 | -4.4408E-03 | 6.5468E-04 | 0 |
| 10 | -99 | -3.9596E-02 | 1.3069E-01 | -2.7209E-01 | 3.4143E-01 | -2.7678E-01 | 1.4654E-01 | -4.8202E-02 |
| 11 | -2.223 | -6.295E-02 | 1.3651E-01 | -1.705E-01 | 1.4245E-01 | -7.8748E-02 | 2.7723E-02 | -5.2526E-03 |
| 12 | -16.821 | -7.2814E-02 | 1.3846E-02 | 3.1226E-03 | -3.7139E-03 | 1.6591E-03 | -4.7048E-04 | 9.2608E-05 |
| 13 | -4.1905 | -4.1414E-02 | 1.1426E-02 | -2.3057E-03 | 3.5016E-04 | -5.2052E-05 | 9.8103E-06 | -1.8253E-06 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 5.388E-01 | -2.961E-01 | 1.134E-01 | -2.971E-02 | 5.081E-03 | -5.113E-04 | 2.296E-05 |
| 2 | -9.116E+00 | 4.801E+00 | -1.83E+00 | 4.894E-01 | -8.692E-02 | 9.188E-03 | -4.366E-04 |
| 3 | -3.048E+02 | 2.895E+02 | -1.988E+02 | 9.591E+01 | -3.081E+01 | 5.914E+00 | -5.131E-01 |
| 4 | 2.858E+04 | -4.278E+04 | 4.593E+04 | -3.445E+04 | 1.712E+04 | -5.068E+03 | 6.756E+02 |
| 6 | 5.859E+03 | -7.404E+03 | 6.699E+03 | -4.228E+03 | 1.767E+03 | -4.392E+02 | 4.914E+01 |
| 7 | -2.111E+03 | 2.138E+03 | -1.554E+03 | 7.901E+02 | -2.666E+02 | 5.358E+01 | -4.853E+00 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 7.6255E-03 | 7.887E-04 | -7.1261E-04 | 1.7242E-04 | -2.219E-05 | 1.5318E-06 | -4.4712E-08 |
| 11 | -2.527E-05 | 3.0053E-04 | -8.5342E-05 | 1.2787E-05 | -1.1352E-06 | 5.6651E-08 | -1.2329E-09 |
| 12 | -1.3025E-05 | 1.3172E-06 | -9.4949E-08 | 4.7572E-09 | -1.5736E-10 | 3.0895E-12 | -2.7268E-14 |
| 13 | 2.5572E-07 | -2.5068E-08 | 1.6968E-09 | -7.8009E-11 | 2.3328E-12 | -4.1013E-14 | 3.2202E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3025 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.0834 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -27.9775 | mm | 0.224 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.7498 | mm | 0.038 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.457 | mm | 0.0517 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.091 | mm | 0.0327 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.247 | mm | 0.042 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.014 deg | 5.12 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
- The printed F-number is 2.25, but the aspheric coefficients, printed to 4 digits up to the 30th
  order, lose accuracy toward the rim, so the full aperture and the outermost field cannot be
  traced; a smaller aperture is used.
- **Doubtful value** `ih` (no ray gets through): printed 5.12; the 4-digit coefficients do not carry
  the chief ray at 50.014 degrees (at 45 degrees it reaches 4.43).
- Aperture: the text prints this F-number.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there. Rays
  that enter at more than 43.8 degrees miss surface 12. No single misprint was found that explains
  it, so the table stays as printed.
- Index: the patent does not say for which light it is. All 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.5183 is the glass with
  1.51680 at the d line.
