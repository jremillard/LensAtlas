# Microscope objective, 4 elements, 16.3209 mm

- lens: US5000548A/library-a
- source: US5000548A
- example: LensLibrary design 5000548a
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: finite
- focal_length_mm: 16.3209
- numerical_aperture: 0.25 at the object
- object_field_mm: 0.5
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A microscope objective, from the patent "Microscope objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 12.893 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.25.
- Fields, object height in mm, in y: 0, 0.5.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are not aimed at the real stop. They go to the paraxial entrance pupil, 17.714 behind
  surface 1 with a diameter of 15.805.
- Image: surface 9, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 15.387 | 1.106 | LAC7 | 3.729 |  |
| 2 | 7.278 | 0.131 | air | 3.799 |  |
| 3 | 7.596 | 2.902 | CAF2 | 3.892 |  |
| 4 | -8.722 | 6.693 | air | 4.022 |  |
| 5 | 407.06 | 1.091 | LAC7 | 4.028 |  |
| 6 | 9.338 | 0.1 | air | 4.084 | stop |
| 7 | 8.876 | 3.025 | CAF2 | 4.176 |  |
| 8 | -14.249 | 170 | air | 4.303 | to the image |
| 9 | infinity |  |  | 5.039 | image |

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| LAC7 | 1.6593632 | 1.6515988 | 1.6482064 |
| CAF2 | 1.4370251 | 1.4338493 | 1.432458 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance at the d line |  | 170 | mm | 0.68 | printed | text |
| f | focal length | d line | 16.3 | mm | 0.0652 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 16.32088 | mm | 0.0163 | zemax | 5000548a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 6.822254 | mm | 0.00682 | zemax | 5000548a.txt |
| zemax_mag | paraxial magnification, magnitude |  | 10.0232 |  | 0.02 | zemax | 5000548a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 5.03917 | mm | 0.0504 | zemax | 5000548a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/5000548a.zmx` and
  `prescription_files/5000548a.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The patent shows focus within 0.05 mm from 0.40 to 0.75 um. The glasses named here give 1.3 to 1.6
  mm, so their dispersion is not that of the patent.
- A second AI compared the numbers with the source and corrected: added the printed focal length `f`
  and how the rays are aimed.
