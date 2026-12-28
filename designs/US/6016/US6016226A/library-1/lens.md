# Microscope objective, 18 elements, 1 mm, f/0.802

- lens: US6016226A/library-1
- source: US6016226A
- example: LensLibrary design 6016226
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 0.802
- half_field_deg: 4.29
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A microscope objective, from the patent "Objective lens for a microscope".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter 1.2467.
- Fields, field angle in deg, in y: 0, 2.1, 3, 4.29.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 30, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | -3.996 | 2.37 | 1.84666 / 23.8 | 0.7755 |  |
| 2 | -2.359 | 1.1 | 1.72916 / 54.7 | 0.9203 |  |
| 3 | 4.68 | 3.7 | air | 0.9716 |  |
| 4 | -7 | 3 | 1.84666 / 23.8 | 1.755 |  |
| 5 | -3.654 | 1 | 1.72916 / 54.7 | 2.337 |  |
| 6 | 50.143 | 10.38 | air | 2.733 |  |
| 7 | -105.29 | 4.4 | 1.456 / 90.3 | 7.083 |  |
| 8 | -11.998 | 0.5 | air | 7.661 | stop |
| 9 | -190.02 | 1 | 1.7725 / 49.6 | 7.975 |  |
| 10 | 17.926 | 5.2 | 1.456 / 90.3 | 8.214 |  |
| 11 | -33.12 | 0.4 | air | 8.661 |  |
| 12 | 87.434 | 6 | 1.497 / 81.6 | 9.053 |  |
| 13 | -15.994 | 1.1 | 1.804 / 46.6 | 9.299 |  |
| 14 | infinity | 0.3 | air | 10.09 |  |
| 15 | 21.737 | 6.7 | 1.456 / 90.3 | 11.38 |  |
| 16 | -73.71 | 1.5 | 1.7433 / 49.2 | 11.43 |  |
| 17 | 18.6 | 9.3 | 1.456 / 90.3 | 11.7 |  |
| 18 | -30.654 | 0.22 | air | 12.3 |  |
| 19 | 41.109 | 7.9 | 1.456 / 90.3 | 13.02 |  |
| 20 | -24.465 | 1.5 | 1.6935 / 53.3 | 13 |  |
| 21 | 421 | 0.54 | air | 13.43 |  |
| 22 | 128.56 | 4.3 | 1.497 / 81.6 | 13.6 |  |
| 23 | -43.495 | 0.22 | air | 13.7 |  |
| 24 | 39.71 | 3.1 | 1.456 / 90.3 | 13.42 |  |
| 25 | 171.29 | 0.22 | air | 13.22 |  |
| 26 | 23.742 | 3.1 | 1.456 / 90.3 | 12.62 |  |
| 27 | 44.992 | 0.24 | air | 12.25 |  |
| 28 | 16.498 | 4 | 1.755 / 52.3 | 11.28 |  |
| 29 | 35.994 | 14.80771882 | air | 10.64 | to the image |
| 30 | infinity |  |  | 0.05789 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | text |
| f_1_6 | focal length of surfaces 1-6 in air |  | -1.6 | mm | 0.051 | printed | text |
| wd | working distance |  | 14.81 | mm | 0.0592 | printed | text |
| dist | distortion | image height 0.075 | -0.5 | % | 0.1 | plot | distortion plot |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/6016226.zmx` and
  `prescription_files/6016226.txt`. They were converted by a script.
- **Corrected** after the patent: the index of lens L12 is 1.456, not 1.465, and the NA 0.62, not
  0.67. The Zemax report of the library has the values before the correction, so it is not used
  here.
- The patent has an image height of 15 with a tube lens of 200, so 0.075 here and a half field of 4.29
  degrees. The Zemax file only goes to 3 degrees, and the semi-diameters belong to that.
- A second AI compared the numbers with the source and corrected: half field.
