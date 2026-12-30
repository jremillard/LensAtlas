# Miniature camera lens with freeform surfaces, 6 elements, 4.662 mm, f/1.61

- lens: US12321040B2/example-1
- source: US12321040B2
- example: Example 1, tables 1, 2, 3
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.662
- f_number: 1.61
- half_field_deg: 40
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd., from the patent "Optical imaging
system". It has 6 elements with 2 freeform surfaces (XY polynomials up to order 10) and 10 even
aspheres. The focal length is 4.662 mm at f/1.61, with a half field of 40 degrees toward the corner
of the image. The free form corrects the distortion of the rectangular image, so x, y and the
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
- Stop: surface 3.
- Entrance pupil diameter 2.8957.
- Fields, field angle in deg as (x, y): (0, 0), (33.8727, 26.7234).
- Wavelengths: 0.555 um. The main one is 0.555 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1.923 | 0.808 | 1.546 / 55.99 | S1 in the patent, element 1 |
| 2 | even asphere | 7.344 | 0.084 | air | S2 in the patent |
| 3 | even asphere | 4.798 | 0.23 | 1.677 / 19.238 | S3 in the patent, element 2, stop |
| 4 | even asphere | 3.01 | 0.544 | air | S4 in the patent |
| 5 | even asphere | 98.881 | 0.366 | 1.546 / 55.99 | S5 in the patent, element 3 |
| 6 | even asphere | -50.756 | 0.302 | air | S6 in the patent |
| 7 | even asphere | 11.518 | 0.335 | 1.677 / 19.238 | S7 in the patent, element 4 |
| 8 | even asphere | 6.545 | 0.42 | air | S8 in the patent |
| 9 | even asphere | 7.192 | 0.763 | 1.546 / 55.99 | S9 in the patent, element 5 |
| 10 | even asphere | -1.614 | 0.47 | air | S10 in the patent |
| 11 | XY polynomial | -1.603 | 0.3 | 1.546 / 55.99 | S11 in the patent, element 6 |
| 12 | XY polynomial | 4.762 | 0.177 | air | S12 in the patent |
| 13 | sphere | infinity | 0.21 | 1.518 / 64.166 | S13 in the patent |
| 14 | sphere | infinity | 0.69 | air | S14 in the patent, to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.02463 | 0.01052 | -0.03910 | 0.10760 | -0.16927 | 0.16509 | -0.10036 | 0.03674 |
| 2 | -18.82319 | -0.05804 | 0.08979 | -0.08341 | 0.02806 | 0.03861 | -0.06076 | 0.03741 |
| 3 | -24.29553 | -0.07712 | 0.14502 | -0.18688 | 0.20428 | -0.16091 | 0.08006 | -0.02048 |
| 4 | -2.54715 | -0.02662 | 0.00748 | 0.29164 | -0.96008 | 1.72741 | -1.88878 | 1.25002 |
| 5 | -50.42694 | -0.06706 | 0.06705 | -0.21308 | 0.26468 | -0.10030 | -0.17839 | 0.25761 |
| 6 | 99 | -0.07657 | -0.06556 | 0.41641 | -1.14173 | 1.69747 | -1.52045 | 0.81553 |
| 7 | 57.69477 | -0.20344 | 0.20314 | -0.29352 | 0.36080 | -0.35705 | 0.24054 | -0.09984 |
| 8 | -11.80172 | -0.19136 | 0.13606 | -0.06897 | -0.00939 | 0.04078 | -0.03056 | 0.01221 |
| 9 | -96.73568 | -0.04917 | -0.01796 | 0.04202 | -0.03452 | 0.01634 | -0.00494 | 0.00094 |
| 10 | -6.33624 | -0.09923 | 0.06664 | -0.04371 | 0.02499 | -0.01000 | 0.00253 | -0.00038 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -0.00734 | 0.00060 |
| 2 | -0.01122 | 0.00134 |
| 3 | 0.00122 | 0.00033 |
| 4 | -0.46007 | 0.07263 |
| 5 | -0.13238 | 0.02484 |
| 6 | -0.24069 | 0.02998 |
| 7 | 0.02358 | -0.00252 |
| 8 | -0.00259 | 0.00023 |
| 9 | -0.00010 | 0 |
| 10 | 0.00003 | 0 |

| term | surface 11 | surface 12 |
|---|---|---|
| K | -5.247311983 | -0.633607968 |
| x^4 y^0 | -0.046419321 | -0.037912874 |
| x^2 y^2 | -0.092505758 | -0.075584121 |
| x^0 y^4 | -0.045677685 | -0.036692250 |
| x^6 y^0 | 0.010762109 | 0.005201984 |
| x^4 y^2 | 0.033147991 | 0.015867212 |
| x^2 y^4 | 0.032647984 | 0.015809116 |
| x^0 y^6 | 0.010520166 | 0.004884637 |
| x^8 y^0 | -0.000824043 | -0.000542624 |
| x^6 y^2 | -0.003535020 | -0.002126024 |
| x^4 y^4 | -0.005317549 | -0.003288797 |
| x^2 y^6 | -0.003342676 | -0.002092199 |
| x^0 y^8 | -0.000760797 | -0.000502259 |
| x^10 y^0 | 0.000021441 | 0.000019136 |
| x^8 y^2 | 0.000105278 | 0.000083851 |
| x^6 y^4 | 0.000256833 | 0.000181843 |
| x^4 y^6 | 0.000206103 | 0.000180055 |
| x^2 y^8 | 0.000104012 | 0.000081805 |
| x^0 y^10 | 0.000017093 | 0.000019739 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.662 | mm | 0.0186 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 4.534 | mm | 0.0363 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -12.589 | mm | 0.101 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 61.506 | mm | 0.492 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -23.02 | mm | 0.184 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 2.492 | mm | 0.0199 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.161 | mm | 0.0173 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (33.8727, 26.7234) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.7 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.699.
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
- **Doubtful value** `ih_d`: with the printed numbers the chief ray cannot be traced to the full
  field; it is lost at 82% of it. The coefficients are printed with only 5 decimals, and rounding of
  that size is enough to move or lose the rays at the edge.
- A second AI compared the numbers with the source. What it found is corrected here: two notes.
- Index: the patent does not say for which light it is. 2 of the 3 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
