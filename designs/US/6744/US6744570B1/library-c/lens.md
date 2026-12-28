# Miniature camera lens, 5 elements, 7.22218 mm, f/4

- lens: US6744570B1/library-c
- source: US6744570B1
- example: LensLibrary design 6744570c
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.22218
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
| 1 | even asphere | 3.658 | 1.456 | 1.48749 / 70.44 | 1.851 | asphere |
| 2 | even asphere | 73.204 | 0.709 | air | 1.28 | asphere |
| 3 | sphere | infinity | 1.347 | air | 0.7077 | stop |
| 4 | even asphere | -3.303 | 1.559 | 1.53048 / 55.72 | 1.34 | asphere |
| 5 | even asphere | -1.519 | 0.1 | air | 1.825 | asphere |
| 6 | even asphere | -5.135 | 1.559 | 1.5834 / 30.23 | 2.138 | asphere |
| 7 | even asphere | -8.75 | 0.2 | air | 2.974 | asphere |
| 8 | even asphere | -7.043 | 1.264 | 1.53048 / 55.72 | 3.144 | asphere |
| 9 | even asphere | 3.768 | 0.5 | air | 3.694 | asphere |
| 10 | sphere | infinity | 0.7 | 1.5168 / 64.2 | 3.843 |  |
| 11 | sphere | infinity | 0.5571648584 | air | 3.93 | to the image |
| 12 | sphere | infinity |  |  | 4.037 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.48749 / 70.44 | 1.4922613 | 1.4874914 | 1.4853434 |
| 1.53048 / 55.72 | 1.537113 | 1.5304819 | 1.5275964 |
| 1.5834 / 30.23 | 1.597089 | 1.5834037 | 1.5777983 |
| 1.5168 / 64.2 | 1.5223747 | 1.5168016 | 1.514328 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.285 | 2.8518E-03 | -1.7675E-04 | 1.4775E-04 | -1.8376E-05 |
| 2 | -17 | 6.3737E-03 | -1.2019E-03 | 1.1025E-04 | -1.4631E-05 |
| 4 | 0.7392 | -1.9887E-02 | -1.8654E-02 | 1.0823E-02 | -9.8268E-04 |
| 5 | -0.74159 | -4.1793E-04 | -2.0223E-04 | -3.3463E-04 | 2.3695E-04 |
| 6 | -1 | -1.4443E-02 | 3.9292E-03 | -4.6118E-05 | -7.7163E-05 |
| 8 | 0 | 3.9723E-04 | 2.8397E-04 | 1.8192E-06 | -4.5178E-07 |
| 9 | -6.5782 | -1.1687E-02 | 7.6776E-04 | -4.9279E-05 | 1.3179E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.223 | mm | 0.0289 | printed | table 3 |
| f_f1 | f/f1, f1 the first lens (surfaces 1-2) |  | 0.92 |  | 0.0092 | printed | table 5 |
| f_fr | f/fR, fR all lenses behind the stop |  | -0.12 |  | 0.0051 | printed | table 5 |
| t4_f | thickness of the fourth lens over focal length (T4/f) |  | 0.17 |  | 0.0051 | printed | table 5 |
| f_f3 | f/f3, magnitude, f3 the third lens |  | 0.29 |  | 0.0051 | printed | table 5 |
| dist | distortion | image height 4.4 | -2.96 | % | 0.1 | plot | distortion plot |
| zemax_f | focal length, magnitude, in the image medium |  | 7.222177 | mm | 0.00722 | zemax | 6744570c.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 0.5571649 | mm | 0.00144 | zemax | 6744570c.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 4.0370565 | mm | 0.0404 | zemax | 6744570c.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/6744570c.zmx` and
  `prescription_files/6744570c.txt`. They were converted by a script.
- The patent has F/3.2; here it is F/4.
- The heading of table 5 has |f1/f3| for the values of condition (4), but the condition in the text is |f/f3|,
  and the printed values are those of f/f3.
- A second AI compared the numbers with the source and corrected: printed focal length added; ratio of
  condition (4) is f/f3, not f1/f3; distortion read again from figure 7C as -2.96 %, not -3.1 %.
