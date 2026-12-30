# Miniature camera lens with freeform surfaces, 6 elements, 6.164 mm, f/2.44

- lens: US12321040B2/example-5
- source: US12321040B2
- example: Example 5, tables 13, 14, 15
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.164
- f_number: 2.44
- half_field_deg: 22
- wavelength_um: 0.5461
- reading: AI

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd., from the patent "Optical imaging
system". It has 6 elements with 2 freeform surfaces (XY polynomials up to order 10) and 10 even
aspheres. The focal length is 6.164 mm at f/2.44, with a half field of 22 degrees toward the corner
of the image. The free form corrects the distortion of the rectangular image, so x, y and the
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
- Entrance pupil diameter 2.5262.
- Fields, field angle in deg as (x, y): (0, 0), (17.9119, 13.6265).
- Wavelengths: 0.5461 um. The main one is 0.5461 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1.53 | 0.903 | 1.546 / 55.99 | S1 in the patent, element 1 |
| 2 | even asphere | -19.068 | 0.111 | air | S2 in the patent |
| 3 | even asphere | 32.852 | 0.22 | 1.668 / 20.377 | S3 in the patent, element 2, stop |
| 4 | even asphere | 3.681 | 0.361 | air | S4 in the patent |
| 5 | even asphere | 38.864 | 0.22 | 1.546 / 55.99 | S5 in the patent, element 3 |
| 6 | even asphere | 8.816 | 0.306 | air | S6 in the patent |
| 7 | even asphere | -22.071 | 0.22 | 1.641 / 23.959 | S7 in the patent, element 4 |
| 8 | even asphere | 10.294 | 1.015 | air | S8 in the patent |
| 9 | even asphere | -6.529 | 0.22 | 1.546 / 55.99 | S9 in the patent, element 5 |
| 10 | even asphere | 3.187 | 0.086 | air | S10 in the patent |
| 11 | XY polynomial | 20.83 | 0.798 | 1.657 / 21.536 | S11 in the patent, element 6 |
| 12 | XY polynomial | -5.878 | 0.05 | air | S12 in the patent |
| 13 | sphere | infinity | 0.11 | 1.519 / 64.197 | S13 in the patent |
| 14 | sphere | infinity | 0.79 | air | S14 in the patent, to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.14153 | -0.01000 | 0.05946 | -0.24523 | 0.57313 | -0.83226 | 0.75002 | -0.40771 |
| 2 | 0 | -0.00286 | 0.09339 | -0.08347 | -0.21002 | 0.68025 | -0.89139 | 0.62344 |
| 3 | 9.00201 | -0.06864 | 0.29637 | -0.08502 | -1.29325 | 3.68997 | -5.20167 | 4.12732 |
| 4 | 3.33433 | -0.10628 | 0.33583 | -0.07341 | -1.36767 | 3.83960 | -5.41806 | 3.95999 |
| 5 | 99 | -0.08136 | 0.79471 | -3.04670 | 11.26266 | -30.60010 | 53.29985 | -57.44265 |
| 6 | 72.21799 | -0.14240 | 1.04699 | -6.56578 | 33.86044 | -116.05448 | 246.40731 | -316.96444 |
| 7 | 98.76403 | -0.34525 | -0.45482 | 5.46841 | -28.04469 | 83.99201 | -154.94584 | 165.96028 |
| 8 | 0 | -0.25027 | 0.15293 | 0.37303 | -1.52775 | 2.95954 | -3.80452 | 3.64199 |
| 9 | 15.35503 | -0.31832 | 0.25489 | 0.05655 | -0.63256 | 1.01153 | -0.83204 | 0.38087 |
| 10 | -50.97515 | -0.12118 | 0.00882 | 0.07284 | -0.14523 | 0.13496 | -0.07095 | 0.02165 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0.12160 | -0.01527 |
| 2 | -0.22575 | 0.03318 |
| 3 | -1.73076 | 0.29674 |
| 4 | -1.10986 | -0.03420 |
| 5 | 35.60311 | -9.73514 |
| 6 | 227.39595 | -69.85628 |
| 7 | -89.71745 | 16.79435 |
| 8 | -2.09454 | 0.48252 |
| 9 | -0.09105 | 0.00883 |
| 10 | -0.00361 | 0.00025 |

| term | surface 11 | surface 12 |
|---|---|---|
| K | -99 | 0 |
| x^4 y^0 | -0.030651360 | -0.052860916 |
| x^2 y^2 | -0.066416848 | -0.117220388 |
| x^0 y^4 | -0.031830363 | -0.056745558 |
| x^6 y^0 | -0.033533538 | 0.008192482 |
| x^4 y^2 | -0.087836279 | 0.033297322 |
| x^2 y^4 | -0.089936683 | 0.041968636 |
| x^0 y^6 | -0.035347021 | 0.005390557 |
| x^8 y^0 | 0.009695577 | -0.002933583 |
| x^6 y^2 | 0.036639387 | -0.011448509 |
| x^4 y^4 | 0.055223274 | -0.019860374 |
| x^2 y^6 | 0.041299779 | -0.017165767 |
| x^0 y^8 | 0.013784333 | 0.000643736 |
| x^10 y^0 | -0.001077407 | 0.000089118 |
| x^8 y^2 | -0.004556904 | 0.000420634 |
| x^6 y^4 | -0.014091356 | -0.000664588 |
| x^4 y^6 | -0.008549258 | 0.002625313 |
| x^2 y^8 | -0.006516538 | 0.001533918 |
| x^0 y^10 | -0.001670349 | -0.000457847 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.164 | mm | 0.0247 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 2.634 | mm | 0.0211 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -6.222 | mm | 0.0498 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -20.927 | mm | 0.167 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -10.92 | mm | 0.0874 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -3.889 | mm | 0.0311 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 7.057 | mm | 0.0565 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (17.9119, 13.6265) deg | 2.52 | mm | 0.0504 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.4 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.41.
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
- **Doubtful value** `ih_d`: printed 2.52, calculated 2.465. The coefficients are printed with only
  5 decimals, and rounding of that size is enough to move or lose the rays at the edge.
- A second AI compared the numbers with the source. What it found is corrected here: two notes.
- Index: the patent does not say for which light it is. 4 of the 5 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
