# Miniature microscope objective, 4 elements, 0.373053 mm

- lens: US7023622B2/table-6
- source: US7023622B2
- example: table 6 of the patent
- type: miniature microscope objective
- elements: 4
- surfaces: sphere, conic, even asphere
- materials: catalog glass
- configurations: 1
- object: finite
- focal_length_mm: 0.373053
- numerical_aperture: 0.6 at the object
- object_field_mm: 0.11
- wavelength_um: 0.55
- reading: LensLibrary

## Description

A miniature microscope objective with plastic aspheres, from the patent "Miniature microscope
objective lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 0.15 from surface 1, in a medium BK7.
- Stop: surface 6. The Zemax report was made without ray aiming: the rays of every field fill the
  paraxial entrance pupil.
- Numerical aperture at the object 0.6.
- Fields, object height in mm, in y: 0, 0.055, 0.11.
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.15 | air | 0.1745 |  |
| 2 | sphere | -23.26136 | 0.9217052 | COC | 0.2856 |  |
| 3 | sphere | -0.6276505 | 0.2880671 | air | 0.5692 | conic |
| 4 | sphere | 4.496001 | 1.171553 | COC | 0.6919 | conic |
| 5 | sphere | -1.129526 | 0.0561837 | air | 0.7539 | conic |
| 6 | even asphere | -2.864257 | 1.536427 | POLYSTYR | 0.7311 | stop, asphere |
| 7 | sphere | -9.683873 | 0.9455018 | air | 0.668 | conic |
| 8 | even asphere | 1.743356 | 2.240533 | COC | 0.603 | asphere |
| 9 | sphere | 0.5305556 | 1.417645 | air | 0.408 | conic |
| 10 | sphere | infinity |  |  | 0.7054 | image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.888 | 0 | 0 | 0 |
| 4 | 8.129 | 0 | 0 | 0 |
| 5 | -5.95 | 0 | 0 | 0 |
| 6 | 0 | 4.1E-01 | -2.1E-01 | 3.1E-02 |
| 7 | -209.664 | 0 | 0 | 0 |
| 8 | 0 | -1.9E-01 | -1.1E-01 | -9.9E-02 |
| 9 | -2.247 | 0 | 0 | 0 |

| material | 0.55 um |
|---|---|
| BK7 | 1.5185224 |
| COC | 1.5357263 |
| POLYSTYR | 1.5945306 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 0.3730534 | mm | 0.0005 | zemax | Liang2006d.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | -0.8579084 | mm | 0.000858 | zemax | Liang2006d.txt |
| zemax_mag | paraxial magnification, magnitude |  | 4.053015 |  | 0.00811 | zemax | Liang2006d.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.705381 | mm | 0.00705 | zemax | Liang2006d.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Liang2006d.zmx` and
  `prescription_files/Liang2006d.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The wavelength is that of the Zemax file. The patent prints none for this table.
- A second AI compared the numbers with the source and corrected: thickness of surface 9 (last digit).
