# Miniature camera lens, 5 elements, 7.21805 mm, f/4

- lens: US6744570B1/library-b
- source: US6744570B1
- example: LensLibrary design 6744570b
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.21805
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
| 1 | even asphere | 3.085 | 1.254 | 1.48749 / 70.44 | 1.64 | asphere |
| 2 | even asphere | 132.361 | 0.519 | air | 1.184 | asphere |
| 3 | sphere | infinity | 1.333 | air | 0.7177 | stop |
| 4 | even asphere | -2.84 | 1.37 | 1.53048 / 55.72 | 1.267 | asphere |
| 5 | even asphere | -1.406 | 0.215 | air | 1.69 | asphere |
| 6 | even asphere | -2.977 | 1.421 | 1.5834 / 30.23 | 1.926 | asphere |
| 7 | even asphere | -4.231 | 0.2 | air | 2.689 | asphere |
| 8 | even asphere | -3.893 | 0.929 | 1.53048 / 55.72 | 2.857 | asphere |
| 9 | even asphere | 4.977 | 0.5 | air | 3.444 | asphere |
| 10 | sphere | infinity | 0.7 | 1.5168 / 64.2 | 3.716 |  |
| 11 | sphere | infinity | 0.5396698903 | air | 3.837 | to the image |
| 12 | sphere | infinity |  |  | 4.035 | image |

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
| 1 | -0.46097 | 1.6932E-03 | -1.1741E-04 | 5.7949E-05 | -7.1896E-05 |
| 2 | -15 | 2.7344E-03 | -2.6419E-03 | -7.5325E-05 | 7.308E-05 |
| 4 | 1 | -3.1677E-02 | -7.5942E-03 | 9.1685E-03 | 4.1558E-04 |
| 5 | -0.75448 | -5.2179E-03 | 2.5889E-03 | -6.8847E-05 | 4.7898E-04 |
| 6 | -0.9599 | -1.8898E-02 | 5.4964E-03 | 3.2997E-04 | -2.6481E-04 |
| 8 | 0 | 4.8378E-04 | 6.0634E-04 | 1.9793E-05 | -1.6558E-06 |
| 9 | -7 | -1.6306E-02 | 9.814E-04 | -4.1108E-05 | 6.5479E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.224 | mm | 0.0289 | printed | table 2 |
| f_f1 | f/f1, f1 the first lens (surfaces 1-2) |  | 1.12 |  | 0.0112 | printed | table 5 |
| f_fr | f/fR, fR all lenses behind the stop |  | -0.48 |  | 0.0051 | printed | table 5 |
| t4_f | thickness of the fourth lens over focal length (T4/f) |  | 0.13 |  | 0.0051 | printed | table 5 |
| f_f3 | f/f3, magnitude, f3 the third lens |  | 0.24 |  | 0.0051 | printed | table 5 |
| dist | distortion | image height 4.4 | -2.5 | % | 0.1 | plot | distortion plot |
| zemax_f | focal length, magnitude, in the image medium |  | 7.218049 | mm | 0.00722 | zemax | 6744570b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 0.5396699 | mm | 0.00144 | zemax | 6744570b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 4.034757 | mm | 0.0403 | zemax | 6744570b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/6744570b.zmx` and
  `prescription_files/6744570b.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The heading of table 5 has |f1/f3| for the values of condition (4), but the condition in the text is |f/f3|,
  and the printed values are those of f/f3.
- A second AI compared the numbers with the source and corrected: printed focal length added; ratio of
  condition (4) is f/f3, not f1/f3. The distortion was read again from figure 6C, with the same value.
