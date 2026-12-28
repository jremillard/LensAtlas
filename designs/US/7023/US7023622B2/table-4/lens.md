# Miniature microscope objective, 4 elements, 0.380217 mm

- lens: US7023622B2/table-4
- source: US7023622B2
- example: table 4 of the patent
- type: miniature microscope objective
- elements: 4
- surfaces: conic, even asphere
- materials: catalog glass
- configurations: 1
- object: finite
- focal_length_mm: 0.380217
- numerical_aperture: 0.6 at the object
- object_field_mm: 0.12
- wavelength_um: 0.59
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
- Fields, object height in mm, in y: 0, 0.06, 0.12.
- Wavelengths: 0.59 um. The main one is 0.59 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.15 | air | 0.1843 |  |
| 2 | sphere | infinity | 1 | COC | 0.2961 |  |
| 3 | sphere | -0.61 | 0.05 | air | 0.5876 | conic |
| 4 | sphere | 2.08 | 1.2 | COC | 0.6364 | conic |
| 5 | sphere | -1.43 | 0.05 | air | 0.6083 | conic |
| 6 | even asphere | -3.21 | 1.49 | POLYSTYR | 0.5817 | stop, asphere |
| 7 | sphere | 2.19 | 1.3 | air | 0.5257 | conic |
| 8 | even asphere | 1.16 | 2.3 | COC | 0.7337 | asphere |
| 9 | sphere | 0.64 | 1.494649 | air | 0.5272 | conic |
| 10 | sphere | infinity |  |  | 0.8523 | image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.647 | 0 | 0 | 0 |
| 4 | -2.467 | 0 | 0 | 0 |
| 5 | -2.84 | 0 | 0 | 0 |
| 6 | 0 | 3.21E-01 | -2E-01 | 7.3E-02 |
| 7 | 6.86 | 0 | 0 | 0 |
| 8 | 0 | -1.55E-01 | -3.8E-02 | 0 |
| 9 | -1.87 | 0 | 0 | 0 |

| material | 0.59 um |
|---|---|
| BK7 | 1.5166987 |
| COC | 1.5336176 |
| POLYSTYR | 1.5902476 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, magnitude | chief ray of a small object height, at the given image plane | 7 |  | 0.51 | printed | text, for the preferred objective of NA 0.6 |
| spot_0 | RMS spot radius | object height 0 mm | 1.708 | um | 0.171 | printed | table 3 |
| spot_0p07 | RMS spot radius | object height 0.07 mm | 1.564 | um | 0.156 | printed | table 3 |
| spot_0p1 | RMS spot radius | object height 0.1 mm | 2.023 | um | 0.202 | printed | table 3 |
| spot_0p12 | RMS spot radius | object height 0.12 mm | 2.326 | um | 0.233 | printed | table 3 |
| zemax_f | focal length, magnitude, in the image medium |  | 0.3802166 | mm | 0.0005 | zemax | Liang2006b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | -1.157913 | mm | 0.00116 | zemax | Liang2006b.txt |
| zemax_mag | paraxial magnification, magnitude |  | 6.467133 |  | 0.0129 | zemax | Liang2006b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.8522705 | mm | 0.00852 | zemax | Liang2006b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Liang2006b.zmx` and
  `prescription_files/Liang2006b.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The magnification of 7 is compared at the given image plane. The Zemax magnification is that of the
  paraxial image, which lies in another plane (1.301 behind the last surface, not 1.495).
- The printed spots do not belong to the printed image plane. There they are 7 to 8 um. At a plane
  about 0.12 closer to the lens they are 0.9 to 2.2 um.
- A second AI compared the numbers with the source and corrected: meaning and place of the printed magnification.
