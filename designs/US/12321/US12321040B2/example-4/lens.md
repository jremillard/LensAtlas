# Wide-angle lens with freeform surfaces, 6 elements, 1.615 mm, f/2.21

- lens: US12321040B2/example-4
- source: US12321040B2
- example: Example 4, tables 10, 11, 12
- type: wide-angle lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.615
- f_number: 2.21
- half_field_deg: 60.25
- wavelength_um: 0.555
- reading: AI

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd., from the patent "Optical imaging system".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 10) and 10 even aspheres. The
focal length is 1.615 mm at f/2.21, with a half field of 60.25 degrees toward the corner of the
image. The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
different.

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
- Entrance pupil diameter 0.7308.
- Fields, field angle in deg as (x, y): (0, 0), (54.4567, 46.3912).
- Wavelengths: 0.555 um. The main one is 0.555 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -4.872 | 0.23 | 1.546 / 55.99 | S1 in the patent, element 1 |
| 2 | even asphere | 1.986 | 0.857 | air | S2 in the patent |
| 3 | even asphere | 5.016 | 0.257 | 1.656 / 21.536 | S3 in the patent, element 2, stop |
| 4 | even asphere | 33.124 | 0.05 | air | S4 in the patent |
| 5 | even asphere | -3.233 | 0.518 | 1.546 / 55.99 | S5 in the patent, element 3 |
| 6 | even asphere | -1.309 | 0.05 | air | S6 in the patent |
| 7 | even asphere | 3.929 | 0.731 | 1.546 / 55.99 | S7 in the patent, element 4 |
| 8 | even asphere | -2.203 | 0.115 | air | S8 in the patent |
| 9 | even asphere | -13.591 | 0.23 | 1.677 / 19.238 | S9 in the patent, element 5 |
| 10 | even asphere | 3.008 | 0.546 | air | S10 in the patent |
| 11 | XY polynomial | 1.2 | 0.538 | 1.546 / 55.99 | S11 in the patent, element 6 |
| 12 | XY polynomial | 1.715 | 0.299 | air | S12 in the patent |
| 13 | sphere | infinity | 0.21 | 1.518 / 64.166 | S13 in the patent |
| 14 | sphere | infinity | 0.69 | air | S14 in the patent, to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.77525 | 0.68762 | -1.00024 | 1.11575 | -0.68563 | 0.02420 | 0.31290 | -0.23884 |
| 2 | 0.34027 | 0.75667 | -0.43830 | 7.37345 | -80.47275 | 401.59359 | -1100.63255 | 1733.79764 |
| 3 | -45.58592 | -0.15219 | -1.65386 | 14.86402 | -116.98965 | 599.68773 | -1994.22257 | 3986.02785 |
| 4 | -99 | -0.06033 | 1.39728 | -14.52525 | 113.43240 | -511.84949 | 1311.40562 | -1973.70303 |
| 5 | -99 | -0.17647 | 3.75727 | -29.20950 | 207.92111 | -911.04749 | 2327.12719 | -3452.38248 |
| 6 | 0.15209 | -0.04275 | -0.00550 | 0.90729 | 3.50419 | -44.08067 | 159.61176 | -279.00346 |
| 7 | -18.90956 | -0.08843 | 0.08249 | 0.31408 | -1.23134 | 0.78508 | 2.97103 | -6.40154 |
| 8 | 2.99636 | -0.06148 | -0.61209 | 3.65520 | -11.30148 | 22.05262 | -28.16881 | 23.05346 |
| 9 | 98.97285 | -0.34839 | 1.54597 | -4.76873 | 10.99266 | -18.52866 | 20.42944 | -13.55974 |
| 10 | -0.83259 | -0.32761 | 1.17675 | -1.91106 | 1.83405 | -1.16185 | 0.52228 | -0.17130 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0.07758 | -0.00956 |
| 2 | -1477.42307 | 530.45287 |
| 3 | -4037.08918 | 1359.15586 |
| 4 | 1707.43924 | -688.01032 |
| 5 | 2782.03821 | -947.50452 |
| 6 | 243.25479 | -85.35839 |
| 7 | 4.90044 | -1.35298 |
| 8 | -10.94430 | 2.29068 |
| 9 | 4.83455 | -0.70042 |
| 10 | 0.03710 | -0.00379 |

| term | surface 11 | surface 12 |
|---|---|---|
| K | -5.101046611 | -0.778103584 |
| x^4 y^0 | -0.007191785 | -0.087879986 |
| x^2 y^2 | -0.023028088 | -0.193072970 |
| x^0 y^4 | -0.015467065 | -0.095280080 |
| x^6 y^0 | -0.044660471 | 0.002068302 |
| x^4 y^2 | -0.129039145 | 0.013960366 |
| x^2 y^4 | -0.115493560 | 0.031801290 |
| x^0 y^6 | -0.042160221 | 0.000138924 |
| x^8 y^0 | 0.014672456 | 0.001211059 |
| x^6 y^2 | 0.052944107 | 0.000176623 |
| x^4 y^4 | 0.084353015 | 0.004542385 |
| x^2 y^6 | 0.044311011 | -0.011236068 |
| x^0 y^8 | 0.017256098 | 0.005092219 |
| x^10 y^0 | -0.001405193 | -0.000238697 |
| x^8 y^2 | -0.005589947 | -0.000406415 |
| x^6 y^4 | -0.012326488 | -0.002244343 |
| x^4 y^6 | -0.012099894 | -0.000960046 |
| x^2 y^8 | -0.003862482 | 0.001869968 |
| x^0 y^10 | -0.002443115 | -0.001213091 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.615 | mm | 0.00646 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -2.555 | mm | 0.0204 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 8.981 | mm | 0.0718 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 3.678 | mm | 0.0294 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 2.7 | mm | 0.051 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -3.618 | mm | 0.0289 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 5.356 | mm | 0.0428 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.4567, 46.3912) deg | 2.856 | mm | 0.0571 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.3 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.321.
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
- A second AI compared the numbers with the source. What it found is corrected here: two notes.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
