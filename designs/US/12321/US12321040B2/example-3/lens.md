# Wide-angle lens with freeform surfaces, 6 elements, 2.62 mm, f/2.23

- lens: US12321040B2/example-3
- source: US12321040B2
- example: Example 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.62
- f_number: 2.23
- half_field_deg: 57
- wavelength_um: 0.555
- reading: AI

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd., from the patent "Optical imaging system".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 10) and 10 even aspheres. The
focal length is 2.62 mm at f/2.23, with a half field of 57 degrees toward the corner of the image.
The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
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
- Entrance pupil diameter 1.1749.
- Fields, field angle in deg as (x, y): (0, 0), (50.9317, 42.7354).
- Wavelengths: 0.555 um. The main one is 0.555 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -9.243 | 0.509 | 1.546 / 55.99 | S1 in the patent, element 1 |
| 2 | even asphere | 5.076 | 1.003 | air | S2 in the patent |
| 3 | even asphere | 4.279 | 1.298 | 1.546 / 55.99 | S3 in the patent, element 2, stop |
| 4 | even asphere | -1.811 | 0.05 | air | S4 in the patent |
| 5 | even asphere | 3.738 | 0.25 | 1.677 / 19.238 | S5 in the patent, element 3 |
| 6 | even asphere | 2.145 | 0.61 | air | S6 in the patent |
| 7 | even asphere | -7.319 | 0.85 | 1.546 / 55.99 | S7 in the patent, element 4 |
| 8 | even asphere | -1.374 | 0.025 | air | S8 in the patent |
| 9 | XY polynomial | 1.648 | 0.362 | 1.64 / 23.959 | S9 in the patent, element 5 |
| 10 | XY polynomial | 0.858 | 0.427 | air | S10 in the patent |
| 11 | even asphere | 1.453 | 0.425 | 1.644 / 23.491 | S11 in the patent, element 6 |
| 12 | even asphere | 1.444 | 0.268 | air | S12 in the patent |
| 13 | sphere | infinity | 0.21 | 1.518 / 64.166 | S13 in the patent |
| 14 | sphere | infinity | 0.69 | air | S14 in the patent, to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -96.71006 | 0.10858 | -0.04792 | 0.01549 | 0.00186 | -0.00459 | 0.00219 | -0.00053 |
| 2 | 8.52327 | 0.16381 | 0.00423 | -0.04065 | -0.16541 | 0.70619 | -1.05562 | 0.81214 |
| 3 | -20.65867 | 0.00412 | 0.20155 | -2.73943 | 17.57854 | -69.56375 | 171.48476 | -256.88110 |
| 4 | -0.54377 | -0.17544 | 0.73027 | -2.54543 | 5.69641 | -8.39970 | 8.04760 | -4.82475 |
| 5 | -39.99832 | -0.19858 | 0.65882 | -2.18393 | 4.51129 | -6.04043 | 5.22882 | -2.81993 |
| 6 | -2.69264 | -0.16825 | 0.32612 | -0.73365 | 1.14623 | -1.18185 | 0.78995 | -0.32889 |
| 7 | -73.32304 | -0.04999 | 0.09669 | -0.08558 | 0.05443 | -0.02321 | 0.00675 | -0.00138 |
| 8 | -1.46752 | 0.04568 | 0.03007 | -0.13882 | 0.18601 | -0.13774 | 0.06339 | -0.01759 |
| 11 | -2.08268 | -0.17581 | 0.02195 | 0.04566 | -0.03087 | 0.00944 | -0.00164 | 0.00017 |
| 12 | -1.0199 | -0.23272 | 0.08944 | -0.02016 | 0.00219 | 0 | -0.00002 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0.00006 | 0 |
| 2 | -0.31963 | 0.05036 |
| 3 | 213.74706 | -75.75077 |
| 4 | 1.64042 | -0.24108 |
| 5 | 0.85939 | -0.11264 |
| 6 | 0.07741 | -0.00785 |
| 7 | 0.00019 | -0.00001 |
| 8 | 0.00266 | -0.00017 |
| 11 | -0.00001 | 0 |
| 12 | 0 | 0 |

| term | surface 9 | surface 10 |
|---|---|---|
| K | -12.50487624 | -3.829676063 |
| x^4 y^0 | 0.027658126 | -0.032626007 |
| x^2 y^2 | 0.052044182 | -0.071540171 |
| x^0 y^4 | 0.027567041 | -0.029643208 |
| x^6 y^0 | -0.052271480 | 0.004142788 |
| x^4 y^2 | -0.161078095 | 0.012336863 |
| x^2 y^4 | -0.154214726 | 0.016086852 |
| x^0 y^6 | -0.049972645 | 0.002049829 |
| x^8 y^0 | 0.013595827 | -0.000776936 |
| x^6 y^2 | 0.054637845 | -0.003328583 |
| x^4 y^4 | 0.090605903 | -0.003014297 |
| x^2 y^6 | 0.048497807 | -0.005221393 |
| x^0 y^8 | 0.011341120 | -0.000368805 |
| x^10 y^0 | -0.001372596 | 0.000048213 |
| x^8 y^2 | -0.006516565 | 0.000306153 |
| x^6 y^4 | -0.014909373 | 0.000309113 |
| x^4 y^6 | -0.015142866 | 0.000412827 |
| x^2 y^8 | -0.004868184 | 0.000541012 |
| x^0 y^10 | -0.000820448 | 0.000038001 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -5.929 | mm | 0.0474 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 2.521 | mm | 0.0202 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -7.935 | mm | 0.0635 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 2.95 | mm | 0.0236 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -3.407 | mm | 0.0273 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 20.721 | mm | 0.166 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (50.9317, 42.7354) deg | 4 | mm | 0.08 | printed | tables and text next to them |

## Printed but not compared

- Total length 7 mm from the first lens to the image. It is the sum of the thicknesses, which gives
  6.977.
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
  field; it is lost at 96% of it. The coefficients are printed with only 5 decimals, and rounding of
  that size is enough to move or lose the rays at the edge.
- A second AI compared the numbers with the source. What it found is corrected here: two notes.
- Index: the patent does not say for which light it is. 2 of the 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
