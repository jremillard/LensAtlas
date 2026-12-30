# Miniature microscope objective, 4 elements, 0.377218 mm

- lens: US7023622B2/table-7
- source: US7023622B2
- example: table 7 of the patent
- type: miniature microscope objective
- elements: 4
- surfaces: conic, even asphere
- materials: catalog glass
- configurations: 1
- object: finite
- focal_length_mm: 0.377218
- numerical_aperture: 0.9 at the object
- object_field_mm: 0.11
- wavelength_um: 0.62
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
- Numerical aperture at the object 0.9.
- Fields, object height in mm, in y: 0, 0.055, 0.11.
- Wavelengths: 0.62 um. The main one is 0.62 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.1 | air | 0.2197 |  |
| 2 | sphere | infinity | 1 | LAK10 | 0.4203 |  |
| 3 | sphere | -0.728 | 0.05 | air | 0.7642 | conic |
| 4 | sphere | 2.538 | 1.1175 | LAK10 | 0.944 | conic |
| 5 | sphere | -1.999 | 0.05 | air | 0.9497 | conic |
| 6 | even asphere | -2.527 | 1.7237 | POLYSTYR | 0.8987 | stop, asphere |
| 7 | sphere | 2.936 | 0.713 | air | 0.7021 | conic |
| 8 | even asphere | 1.105 | 2.5704 | COC | 0.8423 | asphere |
| 9 | sphere | 0.72 | 1.4759 | air | 0.5588 | conic |
| 10 | sphere | infinity |  |  | 0.7734 | image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.729 | 0 | 0 | 0 |
| 4 | -2.669 | 0 | 0 | 0 |
| 5 | -5.409 | 0 | 0 | 0 |
| 6 | 0 | 3.42E-01 | -2.04E-01 | 5.3E-02 |
| 7 | 12.886 | 0 | 0 | 0 |
| 8 | 0 | -1.75E-01 | -5.5E-02 | 0 |
| 9 | -1.92 | 0 | 0 | 0 |

| material | 0.62 um |
|---|---|
| BK7 | 1.5155395 |
| LAK10 | 1.7177924 |
| POLYSTYR | 1.5876183 |
| COC | 1.5323209 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, magnitude | chief ray of a small object height, at the given image plane | 7 |  | 0.51 | printed | text before table 7, "approximately 7" |
| zemax_f | focal length, magnitude, in the image medium |  | 0.3772184 | mm | 0.0005 | zemax | Liang2006e.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | -1.158863 | mm | 0.00116 | zemax | Liang2006e.txt |
| zemax_mag | paraxial magnification, magnitude |  | 6.41191 |  | 0.0128 | zemax | Liang2006e.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.773361 | mm | 0.00773 | zemax | Liang2006e.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- Look again: rays at the edge of the field are lost. A6 of surface 6, -0.204, looks too large, but
  no better number was found.
- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Liang2006e.zmx` and
  `prescription_files/Liang2006e.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The magnification of 7 is compared at the given image plane. The Zemax magnification is that of the
  paraxial image, which lies in another plane (1.260 behind the last surface, not 1.476).
- The wavelength is that of the Zemax file. The patent prints none for this table.
- A second AI compared the numbers with the source and corrected: printed magnification added.
