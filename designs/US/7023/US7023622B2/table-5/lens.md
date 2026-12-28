# Miniature microscope objective, 4 elements, 1.08864 mm

- lens: US7023622B2/table-5
- source: US7023622B2
- example: table 5 of the patent
- type: miniature microscope objective
- elements: 4
- surfaces: conic, even asphere
- materials: catalog glass
- configurations: 1
- object: finite
- focal_length_mm: 1.08864
- numerical_aperture: 0.6 at the object
- object_field_mm: 0.16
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
- Fields, object height in mm, in y: 0, 0.08, 0.16.
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2 | air | 0.2241 |  |
| 2 | sphere | -5.506 | 1.1 | POLYSTYR | 0.3676 | conic |
| 3 | sphere | -1 | 0.1 | air | 0.7129 | conic |
| 4 | even asphere | infinity | 1.2 | POLYSTYR | 0.8255 | asphere |
| 5 | even asphere | infinity | 0.271 | air | 0.7599 | asphere |
| 6 | sphere | -1.275 | 2.784 | POLYSTYR | 0.6793 | stop, conic |
| 7 | sphere | -1.601 | 0.1 | air | 0.891 | conic |
| 8 | even asphere | infinity | 0.748 | POLYSTYR | 0.8577 | asphere |
| 9 | even asphere | infinity | 4.969 | air | 0.7888 | asphere |
| 10 | sphere | infinity |  |  | 0.9845 | image |

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 2 | -1159.02 | 0 | 0 | 0 | 0 |
| 3 | -0.32 | 0 | 0 | 0 | 0 |
| 4 | 0 | 3.48E-01 | -5.2E-02 | 2E-02 | 0 |
| 5 | 0 | -2.09E-01 | -1.1E-02 | 2.2E-02 | 0 |
| 6 | -4.69 | 0 | 0 | 0 | 0 |
| 7 | -5.26 | 0 | 0 | 0 | 0 |
| 8 | 0 | 4.55E-01 | -7.1E-02 | -1.82E-01 | 9E-03 |
| 9 | 0 | 8.48E-01 | -7.47E-01 | 2.33E-01 | 0 |

| material | 0.55 um |
|---|---|
| BK7 | 1.5185224 |
| POLYSTYR | 1.5945306 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 1.088639 | mm | 0.00109 | zemax | Liang2006c.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | -1.63989 | mm | 0.00164 | zemax | Liang2006c.txt |
| zemax_mag | paraxial magnification, magnitude |  | 6.03065 |  | 0.0121 | zemax | Liang2006c.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.9844655 | mm | 0.00984 | zemax | Liang2006c.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Liang2006c.zmx` and
  `prescription_files/Liang2006c.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The object fields and the wavelength are those of the Zemax file. The patent prints an object diameter
  of 0.22, so a height of 0.11 instead of 0.16, and no wavelength for this table.
- A second AI compared the numbers with the source and found no mistake.
