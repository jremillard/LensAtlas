# Zoom projection lens, 7 elements, 19.7 to 25.6 mm, f/2.55 to 2.97

- lens: US9201224B2/library-1
- source: US9201224B2
- example: LensLibrary design 9201224
- type: zoom projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 19.7 to 25.6
- f_number: 2.55 to 2.97
- half_field_deg: 29.6 to 23.2
- wavelength_um: 0.55
- reading: LensLibrary

## Description

A zoom lens for a projector, from the patent "Projector zoom lens and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table. The fields are 0, 0.7 and 1 times it, in y.
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 15, plane.

| position | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|
| 1 | 2.55 | 29.6 | 17.79 | 27.89 |
| 2 | 2.74 | 26.4 | 10.73 | 30.38 |
| 3 | 2.97 | 23.2 | 4.45 | 33.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | 108.87 | 3.5 | 1.7738 / 47.2 | 16.04 |  |
| 2 | even asphere | 17.858 | 26.84 | air | 13.27 | asphere |
| 3 | sphere | 40.677 | 3.5 | 1.9229 / 20.9 | 12.31 |  |
| 4 | sphere | 49.364 | d4 | air | 11.79 |  |
| 5 | sphere | 22.813 | 7.14 | 1.618 / 63.4 | 9.887 | stop |
| 6 | sphere | 87.988 | 0.1 | air | 9.839 |  |
| 7 | sphere | 22.813 | 7.14 | 1.618 / 63.4 | 9.94 |  |
| 8 | sphere | 87.988 | 5.14 | air | 9.151 |  |
| 9 | sphere | -45.11 | 1.58 | 1.8211 / 24.1 | 8.475 |  |
| 10 | even asphere | 30.13 | 1.17 | air | 8.452 | asphere |
| 11 | sphere | 66.65 | 6.63 | 1.5891 / 61.3 | 8.557 |  |
| 12 | sphere | -23.658 | d12 | air | 9.523 |  |
| 13 | sphere | infinity | 1 | 1.5168 / 64.2 | 13.21 |  |
| 14 | sphere | infinity | 0 | air | 13.29 | to the image |
| 15 | sphere | infinity |  |  | 11.54 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3497 | -4.6774E-06 | -7.3181E-09 | -1.6602E-11 | -3.9824E-14 |
| 10 | 7.6314 | 2.5045E-05 | -1.8521E-07 | 8.1282E-10 | -3.7046E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.7 | mm | 0.0788 | printed | text |
| f_3 | focal length | position 3 | 25.6 | mm | 0.102 | printed | text |
| f1_f2_1 | F1/F2, magnitude, F1 the first group (surfaces 1-4), F2 the second (surfaces 5-12) | position 1 | 1.12 |  | 0.0112 | printed | table 4 |
| f2_f21_1 | F2/f21, f21 the front part of the second group (surfaces 5-8) | position 1 | 1.29 |  | 0.0129 | printed | table 4 |
| dist_1 | distortion | position 1, image height 11.2 | -1.4 | % | 0.1 | plot | distortion plot |
| dist_2 | distortion | position 2, image height 11.2 | -0.75 | % | 0.1 | plot | distortion plot |
| dist_3 | distortion | position 3, image height 11.2 | -0.3 | % | 0.1 | plot | distortion plot |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/9201224.zmx` and
  `prescription_files/9201224a.txt`. They were converted by a script.
- **Corrected** after the patent: the aspheric terms of surfaces 2 and 10 start with r^4, not r^2.
  The Zemax report of the library has the values before the correction, so it is not used here.
- The formula of the patent has 1 - k (H/r)^2 under the root. The distortion plots only fit with the
  usual 1 - (1 + k) (H/r)^2, which is used here: the other reading gives +10% at position 1.
- The half field of 26.4 deg is that of the Zemax file. The patent does not print one for the middle
  position. Its Table 21 prints 58.2 deg for the full field at position 1, its text 59.2.
- A second AI compared the numbers with the source and corrected: F-number of position 2 is 2.74
  (FIG. 6), not 2.75.
- **Doubtful values** `f_1`, `f_3` (calculated 19.9547 and 25.8444): the table gives focal lengths
  about 1 % longer than printed. It is right all the same: for the printed screen distance of 2000
  mm the image stays in place within 0.004 mm at all three positions, and the printed ratios of the
  groups fit.
