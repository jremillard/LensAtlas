# Microscope objective, 11 elements, 1.62179 mm, f/0.6

- lens: US4505553A/library-1
- source: US4505553A
- example: LensLibrary design 4505553
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass, catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.62179
- f_number: 0.6
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A microscope objective, from the patent "Microscope objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 15.
- F-number 0.6 (focal length divided by entrance pupil diameter).
- Fields, real image height in mm, in y: 0, 0.06288, 0.12592.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 18, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | -3.779824 | 0.77392 | NBFD5 | 1.817 |  |
| 2 | 3.362896 | 1.88016 | FDS9 | 2.21 |  |
| 3 | -30.476192 | 2.50672 | air | 2.33 |  |
| 4 | 70.50632 | 0.752 | LAK14 | 2.804 |  |
| 5 | 4.4448 | 4.3216 | CAF2 | 2.964 |  |
| 6 | -4.44568 | 0.84608 | KZFS4 | 3.457 |  |
| 7 | -8.470096 | 0.09408 | air | 4.044 |  |
| 8 | 14.01296 | 2.33216 | CAF2 | 4.654 |  |
| 9 | -14.010512 | 0.09408 | air | 4.723 |  |
| 10 | 7.573968 | 3.82608 | CAF2 | 4.683 |  |
| 11 | -8.03616 | 1.4344 | 1.654 / 39.6 | 4.487 |  |
| 12 | 4.722416 | 3.44832 | 1.617 / 62.8 | 3.997 |  |
| 13 | -12.27936 | 0.09408 | air | 3.957 |  |
| 14 | 4.167667821 | 1.84112 | BK10 | 3.163 |  |
| 15 | 7.232624 | 0.07344 | air | 2.648 | stop |
| 16 | 1.80132113 | 1.99568 | SK14 | 1.796 |  |
| 17 | 1.624252731 | 0.5841398463 | air | 0.8946 | to the image |
| 18 | infinity |  |  | 0.1286 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| NBFD5 | 1.7753428 | 1.7620012 | 1.7564173 |
| FDS9 | 1.8720438 | 1.8466577 | 1.8365093 |
| LAK14 | 1.7055126 | 1.696803 | 1.6929931 |
| CAF2 | 1.4370251 | 1.4338493 | 1.432458 |
| KZFS4 | 1.6231993 | 1.6133999 | 1.609196 |
| BK10 | 1.5029566 | 1.497821 | 1.4955214 |
| SK14 | 1.6100283 | 1.6031104 | 1.6000755 |
| 1.654 / 39.6 | 1.665638 | 1.6540032 | 1.6491296 |
| 1.617 / 62.8 | 1.6238107 | 1.617002 | 1.6139898 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f56_surfaces_1_7 | f56 (surfaces 1-7) |  | -7.36 |  | 0.0736 | printed | embodiment 2, scaled by 1.6 |
| f3n_surfaces_11_12 | f3n, focal length in air of the element between surfaces 11 and 12 |  | -4.32 |  | 0.0432 | printed | embodiment 2, scaled by 1.6 |
| zemax_f | focal length, magnitude, in the image medium |  | 1.621788 | mm | 0.00162 | zemax | 4505553.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 0.5834573 | mm | 0.000583 | zemax | 4505553.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.1285687 | mm | 0.00129 | zemax | 4505553.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/4505553.zmx` and
  `prescription_files/4505553.txt`. They were converted by a script.
- Three radii are 1.624, 1.801 and 4.168 here and 1.336, 1.717 and 4.112 in the patent (scaled by
  1.6). The patent is right: its radii give f = 1.000 and f1 = 6.43, and it prints 1 and 6.4. The radii
  of the Zemax file give 1.014 and 5.28 at the scale of the patent. They are kept here, because the
  values with `zemax_` belong to them.
- Two smaller differences from the patent: surface 13 has the radius -12.279 instead of -12.294, and
  the glass of surface 14 is BK10 (1.4978 / 67) instead of 1.497 / 81.61.
- Scaled by 1.6 from embodiment 2 of the patent, and so are the expected values.
- A second AI compared the numbers with the source and corrected: the note on
  the three radii that differ from the patent, and two more differences. The numbers of the Zemax file
  agree.
