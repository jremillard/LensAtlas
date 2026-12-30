# Miniature camera lens with freeform surfaces, 6 elements, 5.927 mm, f/2.43

- lens: US12321040B2/example-6
- source: US12321040B2
- example: Example 6, tables 16, 17, 18
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.927
- f_number: 2.43
- half_field_deg: 22.8
- wavelength_um: 0.5461
- reading: AI

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd., from the patent "Optical imaging
system". It has 6 elements with 2 freeform surfaces (XY polynomials up to order 10) and 10 even
aspheres. The focal length is 5.927 mm at f/2.43, with a half field of 22.8 degrees toward the
corner of the image. The free form corrects the distortion of the rectangular image, so x, y and the
diagonal are different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 2.4391.
- Fields, field angle in deg as (x, y): (0, 0), (18.5872, 14.1557).
- Wavelengths: 0.5461 um. The main one is 0.5461 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1.539 | 0.812 | 1.546 / 55.99 | S1 in the patent, element 1 |
| 2 | even asphere | -41.226 | 0.113 | air | S2 in the patent |
| 3 | even asphere | -78.034 | 0.224 | 1.668 / 20.377 | S3 in the patent, element 2, stop |
| 4 | even asphere | 4.927 | 0.3 | air | S4 in the patent |
| 5 | even asphere | 33.827 | 0.285 | 1.546 / 55.99 | S5 in the patent, element 3 |
| 6 | even asphere | 8.757 | 0.311 | air | S6 in the patent |
| 7 | XY polynomial | -47.87 | 0.301 | 1.641 / 23.959 | S7 in the patent, element 4 |
| 8 | XY polynomial | 10.718 | 1.108 | air | S8 in the patent |
| 9 | even asphere | -6.484 | 0.22 | 1.546 / 55.99 | S9 in the patent, element 5 |
| 10 | even asphere | 5.403 | 0.102 | air | S10 in the patent |
| 11 | even asphere | 10.322 | 0.685 | 1.657 / 21.536 | S11 in the patent, element 6 |
| 12 | even asphere | -44.449 | 0.05 | air | S12 in the patent |
| 13 | sphere | infinity | 0.11 | 1.519 / 64.197 | S13 in the patent |
| 14 | sphere | infinity | 0.79 | air | S14 in the patent, to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1347 | -0.0059 | 0.0401 | -0.1600 | 0.3421 | -0.4398 | 0.3350 | -0.1440 |
| 2 | 0 | -0.0031 | 0.0746 | -0.0760 | 0.0656 | -0.2281 | 0.4462 | -0.4233 |
| 3 | 99 | -0.0717 | 0.3270 | -0.3278 | -0.1116 | 0.5187 | -0.3655 | -0.0549 |
| 4 | 3.1526 | -0.1205 | 0.4755 | -0.7777 | 1.0253 | -1.6165 | 2.3001 | -2.1585 |
| 5 | 99 | -0.0729 | 0.6005 | -1.6925 | 5.1610 | -13.7498 | 25.0648 | -28.3874 |
| 6 | 78.4158 | -0.1203 | 0.6179 | -2.7755 | 13.1122 | -47.0014 | 107.3549 | -148.7441 |
| 9 | 15.0436 | -0.0911 | -0.2475 | -0.0742 | 1.5332 | -2.8618 | 2.5660 | -1.2548 |
| 10 | -31.2131 | 0.2376 | -1.3018 | 2.2410 | -2.1146 | 1.1817 | -0.3958 | 0.0764 |
| 11 | 24.9065 | 0.1686 | -0.7038 | 1.1330 | -1.0167 | 0.5442 | -0.1781 | 0.0349 |
| 12 | 0 | -0.0599 | -0.0132 | 0.0524 | -0.0335 | 0.0051 | 0.0026 | -0.0012 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0.0297 | -0.0018 |
| 2 | 0.1968 | -0.0360 |
| 3 | 0.1733 | -0.0562 |
| 4 | 1.1204 | -0.2208 |
| 5 | 18.0710 | -4.8737 |
| 6 | 113.7567 | -36.7396 |
| 9 | 0.3211 | -0.0336 |
| 10 | -0.0076 | 0.0003 |
| 11 | -0.0038 | 0.0002 |
| 12 | 0.0002 | 0 |

| term | surface 7 | surface 8 |
|---|---|---|
| K | -90.82545401 | 0 |
| x^4 y^0 | -0.368603495 | -0.249737565 |
| x^2 y^2 | -0.738703108 | -0.501124122 |
| x^0 y^4 | -0.372773121 | -0.255694396 |
| x^6 y^0 | 0.136447701 | 0.177815919 |
| x^4 y^2 | 0.398790120 | 0.539515778 |
| x^2 y^4 | 0.425483578 | 0.532498668 |
| x^0 y^6 | 0.134841284 | 0.198082327 |
| x^8 y^0 | -0.150768071 | -0.145872113 |
| x^6 y^2 | -0.528024353 | -0.592926840 |
| x^4 y^4 | -0.860252626 | -0.878642471 |
| x^2 y^6 | -0.659911823 | -0.578762816 |
| x^0 y^8 | -0.078587342 | -0.166563241 |
| x^10 y^0 | -0.119911776 | 0.092807453 |
| x^8 y^2 | -0.724974748 | 0.457834031 |
| x^6 y^4 | -1.336004995 | 0.958501016 |
| x^4 y^6 | -1.274769066 | 0.892483796 |
| x^2 y^8 | -0.559594893 | 0.472748726 |
| x^0 y^10 | -0.242256911 | 0.087904185 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.927 | mm | 0.0237 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 2.734 | mm | 0.0219 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -6.927 | mm | 0.0554 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -21.714 | mm | 0.174 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -13.63 | mm | 0.109 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.359 | mm | 0.0429 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 12.806 | mm | 0.102 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (18.5872, 14.1557) deg | 2.52 | mm | 0.0504 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.4 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.411.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The terms of the even aspheres are printed with 5 decimals (4 in example 6). This rounding is as
  large as the high terms themselves, so rays near the rim and the sharpness are not reliable.
- The last thickness is the sum of two printed ones: the filter to the image, and the small value in
  the row of the imaging plane, a shift of focus.
- The patent prints no entrance pupil. It is the focal length divided by the F-number. It gives one
  field angle, taken here as the diagonal of a 4:3 image.
- The column between X^6 Y^4 and X^2 Y^8 is labeled X^6 Y^6 in the patent. It was taken as X^4 Y^6,
  which would be missing otherwise.
- **Doubtful value** `ih_d`: with the printed numbers the chief ray cannot be traced to the full
  field; it is lost at 76% of it. The coefficients are printed with only 5 decimals, and rounding of
  that size is enough to move or lose the rays at the edge.
- A second AI compared the numbers with the source. What it found is corrected here: two notes.
- Index: the patent does not say for which light it is. 4 of the 5 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
