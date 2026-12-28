# Microscope objective, 4 elements, 17.7902 mm

- lens: US5000548A/library-b
- source: US5000548A
- example: LensLibrary design 5000548b
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: finite
- focal_length_mm: 17.7902
- numerical_aperture: 0.25 at the object
- object_field_mm: 0.4
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A microscope objective, from the patent "Microscope objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 8.489 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.25.
- Fields, object height in mm, in y: 0, 0.2, 0.4.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are not aimed at the real stop. They go to the paraxial entrance pupil, 65.366 in
  front of surface 1 with a diameter of 29.371. It lies in front of the object, so the rays are
  extended backward to it.
- Image: surface 9, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 14.783 | 1.287 | LAC7 | 2.718 |  |
| 2 | 5.761 | 0.05 | air | 2.86 |  |
| 3 | 5.842 | 3.122 | CAF2 | 2.915 |  |
| 4 | -6.772 | 17.329 | air | 3.201 |  |
| 5 | 701.163 | 1.306 | LAC7 | 3.986 |  |
| 6 | 10.413 | 0.05 | air | 4.068 | stop |
| 7 | 9.934 | 3.225 | CAF2 | 4.118 |  |
| 8 | -11.648 | 170 | air | 4.294 | to the image |
| 9 | infinity |  |  | 4.142 | image |

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| LAC7 | 1.6593632 | 1.6515988 | 1.6482064 |
| CAF2 | 1.4370251 | 1.4338493 | 1.432458 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance at the d line |  | 170 | mm | 0.68 | printed | text |
| f | focal length | d line | 17.8 | mm | 0.0712 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 17.79015 | mm | 0.0178 | zemax | 5000548b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | -7.91062 | mm | 0.00791 | zemax | 5000548b.txt |
| zemax_mag | paraxial magnification, magnitude |  | 10.01506 |  | 0.02 | zemax | 5000548b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 4.141784 | mm | 0.0414 | zemax | 5000548b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/5000548b.zmx` and
  `prescription_files/5000548b.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The patent shows focus within 0.05 mm from 0.40 to 0.75 um. The glasses named here give 1.3 to 1.6
  mm, so their dispersion is not that of the patent.
- A second AI compared the numbers with the source and corrected: added the printed focal length `f`
  and how the rays are aimed.
