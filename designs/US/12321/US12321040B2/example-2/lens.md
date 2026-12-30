# Miniature camera lens with freeform surfaces, 6 elements, 4.423 mm, f/1.84

- lens: US12321040B2/example-2
- source: US12321040B2
- example: Example 2, tables 4, 5, 6
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.423
- f_number: 1.84
- half_field_deg: 41.5
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd., from the patent "Optical imaging
system". It has 6 elements with 2 freeform surfaces (XY polynomials up to order 10) and 10 even
aspheres. The focal length is 4.423 mm at f/1.84, with a half field of 41.5 degrees toward the
corner of the image. The free form corrects the distortion of the rectangular image, so x, y and the
diagonal are different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 2.4038.
- Fields, field angle in deg as (x, y): (0, 0), (35.2901, 27.9609).
- Wavelengths: 0.555 um. The main one is 0.555 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1.649 | 0.665 | 1.546 / 56.114 | S1 in the patent, element 1 |
| 2 | even asphere | 4.843 | 0.123 | air | S2 in the patent, stop |
| 3 | even asphere | 6.551 | 0.23 | 1.678 / 19.246 | S3 in the patent, element 2 |
| 4 | even asphere | 3.277 | 0.363 | air | S4 in the patent |
| 5 | even asphere | 8.908 | 0.23 | 1.62 / 25.798 | S5 in the patent, element 3 |
| 6 | even asphere | 14.804 | 0.359 | air | S6 in the patent |
| 7 | even asphere | 2.609 | 0.23 | 1.678 / 19.246 | S7 in the patent, element 4 |
| 8 | even asphere | 2.334 | 0.414 | air | S8 in the patent |
| 9 | even asphere | 30.672 | 0.559 | 1.546 / 56.114 | S9 in the patent, element 5 |
| 10 | even asphere | -1.723 | 0.576 | air | S10 in the patent |
| 11 | XY polynomial | -1.815 | 0.36 | 1.546 / 56.114 | S11 in the patent, element 6 |
| 12 | XY polynomial | 5.519 | 0.141 | air | S12 in the patent |
| 13 | sphere | infinity | 0.21 | 1.518 / 64.166 | S13 in the patent |
| 14 | sphere | infinity | 0.64 | air | S14 in the patent, to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.98513 | 0.00312 | 0.18191 | -0.68746 | 1.63266 | -2.44287 | 2.31956 | -1.35864 |
| 2 | -23.25336 | -0.00967 | -0.25617 | 1.26258 | -3.30731 | 5.28002 | -5.24868 | 3.16236 |
| 3 | 21.36453 | -0.14734 | 0.29791 | -0.95981 | 3.11155 | -6.60736 | 8.72524 | -6.94053 |
| 4 | 5.85935 | -0.12034 | 0.50950 | -2.26163 | 7.75816 | -16.88820 | 22.98225 | -18.95154 |
| 5 | -65.75838 | -0.03398 | -0.52664 | 2.92887 | -9.32779 | 17.76489 | -20.92182 | 14.90774 |
| 6 | -99 | -0.12356 | 0.09006 | -0.06528 | -0.14638 | 0.16983 | 0.13265 | -0.34431 |
| 7 | -28.9422 | -0.06757 | -0.05399 | 0.18094 | -0.22792 | 0.14817 | -0.05227 | 0.00965 |
| 8 | -20.37693 | -0.07652 | -0.02736 | 0.11658 | -0.14182 | 0.08990 | -0.03170 | 0.00617 |
| 9 | 25.26666 | -0.02401 | -0.03977 | 0.09110 | -0.08719 | 0.04652 | -0.01481 | 0.00277 |
| 10 | -2.24785 | 0.04364 | -0.05471 | 0.07195 | -0.04545 | 0.01642 | -0.00372 | 0.00053 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0.44812 | -0.06388 |
| 2 | -1.05356 | 0.14793 |
| 3 | 3.04836 | -0.56858 |
| 4 | 8.67095 | -1.68982 |
| 5 | -5.89281 | 0.99723 |
| 6 | 0.22213 | -0.04745 |
| 7 | -0.00078 | 0.00001 |
| 8 | -0.00060 | 0.00002 |
| 9 | -0.00028 | 0.00001 |
| 10 | -0.00004 | 0 |

| term | surface 11 | surface 12 |
|---|---|---|
| K | -7.092122856 | -5.978745277 |
| x^4 y^0 | -0.055261014 | -0.041045536 |
| x^2 y^2 | -0.101981088 | -0.074652182 |
| x^0 y^4 | -0.052375170 | -0.036929893 |
| x^6 y^0 | 0.015149263 | 0.006417113 |
| x^4 y^2 | 0.045944628 | 0.019576697 |
| x^2 y^4 | 0.045253987 | 0.019645599 |
| x^0 y^6 | 0.015159142 | 0.005890101 |
| x^8 y^0 | -0.001429364 | -0.000843248 |
| x^6 y^2 | -0.006052558 | -0.003237262 |
| x^4 y^4 | -0.009244802 | -0.005174942 |
| x^2 y^6 | -0.006226979 | -0.003238344 |
| x^0 y^8 | -0.001478159 | -0.000749957 |
| x^10 y^0 | 0.000046198 | 0.000042239 |
| x^8 y^2 | 0.000240185 | 0.000188891 |
| x^6 y^4 | 0.000535256 | 0.000417617 |
| x^4 y^6 | 0.000547717 | 0.000412417 |
| x^2 y^8 | 0.000303318 | 0.000183268 |
| x^0 y^10 | 0.000046096 | 0.000041428 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.423 | mm | 0.0177 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 4.265 | mm | 0.0341 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -9.963 | mm | 0.0797 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 35.551 | mm | 0.284 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -49.52 | mm | 0.396 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 3.007 | mm | 0.0241 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.459 | mm | 0.0197 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (35.2901, 27.9609) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.1 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.1.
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
- **Doubtful value** `ih_d`: printed 4, calculated 3.571. The coefficients are printed with only 5
  decimals, and rounding of that size is enough to move or lose the rays at the edge.
- A second AI compared the numbers with the source. What it found is corrected here: two notes.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
