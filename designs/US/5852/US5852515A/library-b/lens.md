# Stereo microscope objective, 6 elements, 300 mm, f/6

- lens: US5852515A/library-b
- source: US5852515A
- example: LensLibrary design 5852515b
- type: stereo microscope objective
- elements: 6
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
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 59.9883 | 7 | 1.48749 / 70.21 | 25.46 |  |
| 2 | -305.8585 | 1 | air | 25.41 |  |
| 3 | 45.2752 | 7.652 | 1.497 / 81.61 | 22.89 |  |
| 4 | 77.3291 | 6.3079 | air | 21.49 | stop |
| 5 | 48.3261 | 8.3698 | 1.51633 / 64.15 | 19.15 |  |
| 6 | -184.8373 | 5.1552 | 1.6668 / 33.05 | 17.88 |  |
| 7 | 28.9792 | 6.5 | air | 14.73 |  |
| 8 | -74.8316 | 3.5 | 1.58913 / 61.18 | 14.58 |  |
| 9 | 46.0791 | 18.3043 | air | 14.45 |  |
| 10 | 123.5716 | 6 | 1.74077 / 27.79 | 17.5 |  |
| 11 | -300.052 | 150.2015475 | air | 17.66 | to the image |
| 12 | infinity |  |  | 21.26 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.48749 / 70.21 | 1.4922777 | 1.4874914 | 1.4853372 |
| 1.497 / 81.61 | 1.5011649 | 1.4970012 | 1.4950774 |
| 1.51633 / 64.15 | 1.5219041 | 1.5163316 | 1.5138585 |
| 1.6668 / 33.05 | 1.6810828 | 1.6668039 | 1.6609156 |
| 1.58913 / 61.18 | 1.595813 | 1.5891319 | 1.5861873 |
| 1.74077 / 27.79 | 1.7597099 | 1.7407752 | 1.7330649 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | text |
| f_1_4 | focal length of surfaces 1-4 in air |  | 68.2489 | mm | 0.546 | printed | text |
| f_5_7 | focal length of surfaces 5-7 in air |  | -90.6736 | mm | 0.725 | printed | text |
| f_8_9 | focal length of surfaces 8-9 in air |  | -47.8936 | mm | 0.383 | printed | text |
| f_10_11 | focal length of surfaces 10-11 in air |  | 118.8715 | mm | 0.951 | printed | text |
| wd | working distance |  | 150.2042 | mm | 0.601 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 299.9867 | mm | 0.3 | zemax | 5852515b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 150.2015 | mm | 0.15 | zemax | 5852515b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 21.263995 | mm | 0.213 | zemax | 5852515b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/5852515b.zmx` and
  `prescription_files/5852515b.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The patent does not state an entrance pupil, a stop or a field angle. Those here are from the library, and
  the f-number follows from them. The plots of the patent (FIG. 9) are for a numerical aperture of 0.03 at
  the object and an object height of 52.4 mm.
- A second AI compared the numbers with the source and found no mistake.
