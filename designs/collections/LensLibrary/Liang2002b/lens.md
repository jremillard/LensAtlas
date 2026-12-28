# Endoscope objective, 3 elements, 1.49333 mm (Liang2002b)

- lens: LensLibrary/Liang2002b
- source: LensLibrary
- example: LensLibrary design Liang2002b
- type: endoscope objective
- elements: 3
- surfaces: conic
- materials: catalog glass
- configurations: 1
- object: finite
- focal_length_mm: 1.49333
- numerical_aperture: 0.4 at the object
- object_field_mm: 0.125
- wavelength_um: 0.64
- reading: LensLibrary

## Description

A miniature objective for a confocal microendoscope, after C. Liang and others, 2002.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 0.17 from surface 1, in a medium BK7.
- Stop: surface 5.
- Numerical aperture at the object 0.4.
- Fields, object height in mm, in y: 0, 0.0625, 0.125.
- Wavelengths: 0.64 um. The main one is 0.64 um.
- Image: surface 8, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 0.15 | air | 0.1745 |  |
| 2 | infinity | 1 | PMMA | 0.2446 |  |
| 3 | -1.019295 | 0.15 | air | 0.5002 | conic |
| 4 | 1.152679 | 2 | PMMA | 0.5632 | conic |
| 5 | infinity | 0.5 | air | 0.4774 | stop |
| 6 | 1.632929 | 2 | PMMA | 0.55 | conic |
| 7 | infinity | 3.610551 | air | 0.5367 | to the image |
| 8 | infinity |  |  | 0.5023 | image |

| surface | K |
|---|---|
| 3 | 0.5844 |
| 4 | -1.933 |
| 6 | -3.984 |

| material | 0.64 um |
|---|---|
| BK7 | 1.5148462 |
| PMMA | 1.4897314 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 1.493325 | mm | 0.00149 | zemax | Liang2002b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | -2.363561 | mm | 0.00236 | zemax | Liang2002b.txt |
| zemax_mag | paraxial magnification, magnitude |  | 3.980968 |  | 0.00796 | zemax | Liang2002b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.502308 | mm | 0.00502 | zemax | Liang2002b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Liang2002b.zmx` and
  `prescription_files/Liang2002b.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
