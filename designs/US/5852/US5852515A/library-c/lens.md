# Stereo microscope objective, 6 elements, 200 mm, f/4

- lens: US5852515A/library-c
- source: US5852515A
- example: LensLibrary design 5852515c
- type: stereo microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 4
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
- Stop: surface 7.
- Entrance pupil diameter 50.
- Fields, field angle in deg, in y: 0, 2, 4.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 44.1653 | 7 | 1.48749 / 70.21 | 26.68 |  |
| 2 | 200.473 | 0.8 | air | 26.73 |  |
| 3 | 45.1729 | 4.9 | 1.497 / 81.61 | 24.53 |  |
| 4 | 74.1478 | 1 | air | 23.82 |  |
| 5 | 31.2811 | 11.4965 | 1.497 / 81.61 | 21.17 |  |
| 6 | 139.0851 | 5.6941 | 1.8044 / 39.59 | 18.39 |  |
| 7 | 21.0069 | 28.9681 | air | 13.75 | stop |
| 8 | -27.1947 | 4.2 | 1.48749 / 70.21 | 12.55 |  |
| 9 | -79.5088 | 1.9322 | air | 13.34 |  |
| 10 | 84.549 | 5.0287 | 1.6398 / 34.46 | 13.79 |  |
| 11 | infinity | 71.57962344 | air | 13.8 | to the image |
| 12 | infinity |  |  | 14.27 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.48749 / 70.21 | 1.4922777 | 1.4874914 | 1.4853372 |
| 1.497 / 81.61 | 1.5011649 | 1.4970012 | 1.4950774 |
| 1.8044 / 39.59 | 1.8187181 | 1.804404 | 1.7984082 |
| 1.6398 / 34.46 | 1.652923 | 1.6398036 | 1.6343749 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | text |
| f_1_4 | focal length of surfaces 1-4 in air |  | 75.7738 | mm | 0.606 | printed | text |
| f_5_7 | focal length of surfaces 5-7 in air |  | -73.3306 | mm | 0.587 | printed | text |
| f_8_9 | focal length of surfaces 8-9 in air |  | -87.0752 | mm | 0.697 | printed | text |
| f_10_11 | focal length of surfaces 10-11 in air |  | 132.1493 | mm | 1.06 | printed | text |
| wd | working distance |  | 71.5807 | mm | 0.286 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 199.9985 | mm | 0.2 | zemax | 5852515c.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 71.57962 | mm | 0.0716 | zemax | 5852515c.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 14.269695 | mm | 0.143 | zemax | 5852515c.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/5852515c.zmx` and
  `prescription_files/5852515c.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- This is example 6 of the patent.
- The Abbe number of the last lens is 34.46 in the patent and 34.48 in the Zemax file. The indices from the
  Zemax report are for 34.48. The difference is about 0.00001.
- The patent does not state an entrance pupil, a stop or a field angle. Those here are from the library, and
  the f-number follows from them. The plots of the patent (FIG. 13) are for a numerical aperture of 0.05 at
  the object and an object height of 31.43 mm.
- A second AI compared the numbers with the source and corrected: Abbe number of the last lens.
