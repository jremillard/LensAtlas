# Microscope objective, 6 elements, 20.0031 mm, f/1 (Yu2024)

- lens: LensLibrary/Yu2024
- source: LensLibrary
- example: LensLibrary design Yu2024
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.0031
- f_number: 1
- wavelength_um: 0.8, 1.05, 1.3
- reading: LensLibrary

## Description

An air objective for two-photon microscopy with a working distance of 20 mm and a large field (Yu and
others, Nature Methods, 2024). It focuses through a cover glass into water. The focal length in the
water is 26.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 20.
- Fields, paraxial image height in mm, in y: 0, 3, -3.
- Wavelengths: 0.8, 1.05, 1.3 um. The main one is 0.8 um.
- Image: surface 15, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | -1 | air | 10 | stop |
| 2 | -14.773 | 13.669 | S-LAH58 | 10.86 |  |
| 3 | 1572.581 | 12.899 | S-LAL21 | 17.99 |  |
| 4 | -26.775 | 1.692 | air | 19.76 |  |
| 5 | 240.655 | 7.464 | S-LAH59 | 21.19 |  |
| 6 | -60.321 | 5.621 | air | 21.37 |  |
| 7 | 47.162 | 10.302 | S-FPM2 | 18.84 |  |
| 8 | -41.597 | 1.999 | S-NPH3 | 18.25 |  |
| 9 | 84.414 | 0.5 | air | 17.21 |  |
| 10 | 22.719 | 8.777 | S-LAH58 | 16.84 |  |
| 11 | 45.328 | 2.194 | air | 14.98 |  |
| 12 | infinity | 20.006 | air | 15.2 |  |
| 13 | infinity | 0.17 | N-BK7 | 3.096 |  |
| 14 | infinity | 0.35 | SEAWATER | 3.034 | to the image |
| 15 | infinity |  |  | 2.887 | image |

| material | 0.8 um | 1.05 um | 1.3 um |
|---|---|---|---|
| S-LAH58 | 1.8679218 | 1.8596092 | 1.854298 |
| S-LAL21 | 1.6934011 | 1.6878143 | 1.6840029 |
| S-LAH59 | 1.803595 | 1.7964746 | 1.7916792 |
| S-FPM2 | 1.5888752 | 1.5851329 | 1.5825498 |
| S-NPH3 | 1.9244914 | 1.9075839 | 1.8979653 |
| N-BK7 | 1.5107762 | 1.5068202 | 1.5037035 |
| SEAWATER | 1.3349003 | 1.3309927 | 1.3269503 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_air | focal length in air |  | 20 | mm | 0.2 | printed | Yu et al., Nature Methods 2024 |
| na | numerical aperture at the image: index of the water times the sine of the marginal ray | 0.8 um, axis | 0.5 |  | 0.051 | printed | Yu et al., Nature Methods 2024 |
| zemax_f | focal length, magnitude, in the image medium |  | 26.70212 | mm | 0.0267 | zemax | Yu2024.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 2.8868535 | mm | 0.0289 | zemax | Yu2024.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Yu2024.zmx` and
  `prescription_files/Yu2024.txt`. They were converted by a script.
- A second AI compared the numbers with the source and corrected: number of elements
  (6, the cover glass and the water had been counted as lenses); it is an air objective, not one for
  water immersion; focal length and F-number of the header are now those in air; the definition of the
  numerical aperture.
