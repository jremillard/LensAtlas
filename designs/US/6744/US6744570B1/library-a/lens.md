# Miniature camera lens, 5 elements, 7.277 mm, f/4

- lens: US6744570B1/library-a
- source: US6744570B1
- example: LensLibrary design 6744570a
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.277
- f_number: 4
- half_field_deg: 30
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A lens for a mobile phone, with plastic aspheres, from the patent "Taking lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 3.
- F-number 4 (paraxial working F-number, at the image).
- Fields, field angle in deg, in y: 0, 20, 30.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | even asphere | 3.548 | 1.161 | 1.58913 / 61.28 | 1.634 | asphere |
| 2 | even asphere | 16.802 | 0.593 | air | 1.174 | asphere |
| 3 | sphere | infinity | 1.343 | air | 0.7324 | stop |
| 4 | even asphere | -3.817 | 1.377 | 1.53048 / 55.72 | 1.341 | asphere |
| 5 | even asphere | -1.576 | 0.447 | air | 1.73 | asphere |
| 6 | even asphere | -2.73 | 1.686 | 1.5834 / 30.23 | 1.994 | asphere |
| 7 | even asphere | -4.28 | 0.1 | air | 2.828 | asphere |
| 8 | even asphere | -5.779 | 0.833 | 1.53048 / 55.72 | 2.978 | asphere |
| 9 | even asphere | 5.219 | 0.5 | air | 3.572 | asphere |
| 10 | sphere | infinity | 0.7 | 1.5168 / 64.2 | 3.818 |  |
| 11 | sphere | infinity | 0.5437663997 | air | 3.934 | to the image |
| 12 | sphere | infinity |  |  | 4.078 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.22437 | 2.5359E-03 | 4.2096E-04 | 1.2178E-05 | 8.8312E-06 |
| 2 | 15 | 6.0134E-03 | -1.2266E-03 | 5.8101E-04 | -1.1992E-04 |
| 4 | 1 | -2.3442E-02 | -7.8672E-03 | 7.5751E-03 | -3.5641E-04 |
| 5 | -0.73308 | -3.8537E-03 | 6.4572E-04 | -2.0007E-04 | 4.8166E-04 |
| 6 | -0.980356 | -2.0508E-02 | 5.8512E-03 | -4.3953E-05 | -1.12E-04 |
| 9 | -3.4561 | -1.4117E-02 | 6.5211E-04 | -1.1832E-05 | -5.6001E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.277 | mm | 0.0291 | printed | table 1 |
| f_f1 | f/f1, f1 the first lens (surfaces 1-2) |  | 0.98 |  | 0.0098 | printed | table 5 |
| f_fr | f/fR, fR all lenses behind the stop |  | -0.2 |  | 0.051 | printed | table 5 |
| t4_f | thickness of the fourth lens over focal length (T4/f) |  | 0.11 |  | 0.0051 | printed | table 5 |
| f_f3 | f/f3, magnitude, f3 the third lens |  | 0.34 |  | 0.0051 | printed | table 5 |
| dist | distortion | image height 4.4 | -2.5 | % | 0.1 | plot | distortion plot |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/6744570a.zmx` and
  `prescription_files/6744570a.txt`. They were converted by a script.
- **Corrected** after the patent: A10 of surface 5 is 4.8166E-4, not 4.8166E-34. The Zemax report of
  the library has the values before the correction, so it is not used here.
- The heading of table 5 has |f1/f3| for the values of condition (4), but the condition in the text is |f/f3|,
  and the printed values are those of f/f3.
- A second AI compared the numbers with the source and corrected: printed focal length added; ratio of
  condition (4) is f/f3, not f1/f3; conics of surfaces 1, 5, 6 and 9 with all digits of the patent (the Zemax
  file rounds them).
