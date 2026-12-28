# Stereo microscope objective, 4 elements, 300 mm, f/6

- lens: US5852515A/library-a
- source: US5852515A
- example: LensLibrary design 5852515a
- type: stereo microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 6
- half_field_deg: 4
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

The common objective of a stereo microscope, with the object in its focal plane, from the patent
"Microscope objective and single objective type binocular stereomicroscope system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter 50.
- Fields, field angle in deg, in y: 0, 2, 4.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 8, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 128.4194 | 5 | 1.497 / 81.61 | 25.51 |  |
| 2 | -1400.5103 | 2 | air | 25.26 |  |
| 3 | 58.7447 | 6.5842 | 1.6779 / 55.33 | 24.17 |  |
| 4 | -380.3135 | 3.1819 | 1.64769 / 33.8 | 24.05 | stop |
| 5 | 167.1297 | 2.073 | air | 22.92 |  |
| 6 | 263.7734 | 11.213 | 1.6779 / 55.33 | 22.56 |  |
| 7 | 47.1098 | 229.9412597 | air | 19.92 | to the image |
| 8 | infinity |  |  | 21.11 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.497 / 81.61 | 1.5011649 | 1.4970012 | 1.4950774 |
| 1.6779 / 55.33 | 1.6864385 | 1.6779024 | 1.6741914 |
| 1.64769 / 33.8 | 1.6612485 | 1.6476937 | 1.6420939 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | text |
| f_1_2 | focal length of surfaces 1-2 in air |  | 236.9441 | mm | 1.9 | printed | text |
| f_3_5 | focal length of surfaces 3-5 in air |  | 124.9586 | mm | 1 | printed | text |
| f_6_7 | focal length of surfaces 6-7 in air |  | -86.4108 | mm | 0.691 | printed | text |
| wd | working distance |  | 229.9422 | mm | 0.92 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 299.9918 | mm | 0.3 | zemax | 5852515a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 229.9413 | mm | 0.23 | zemax | 5852515a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 21.106875 | mm | 0.211 | zemax | 5852515a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/5852515a.zmx` and
  `prescription_files/5852515a.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The patent does not state an entrance pupil, a stop or a field angle. Those here are from the library, and
  the f-number follows from them. The plots of the patent (FIG. 8) are for a numerical aperture of 0.03 at
  the object and an object height of 52.4 mm.
- A second AI compared the numbers with the source and found no mistake.
