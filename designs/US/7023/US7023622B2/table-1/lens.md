# Miniature microscope objective, 3 elements, 0.779875 mm

- lens: US7023622B2/table-1
- source: US7023622B2
- example: table 1 of the patent
- type: miniature microscope objective
- elements: 3
- surfaces: sphere, conic, even asphere
- materials: catalog glass
- configurations: 1
- object: finite
- focal_length_mm: 0.779875
- numerical_aperture: 0.4 at the object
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
- Stop: surface 5. The Zemax report was made without ray aiming: the rays of every field fill the
  paraxial entrance pupil.
- Numerical aperture at the object 0.4.
- Fields, object height in mm, in y: 0, 0.06, 0.12.
- Wavelengths: 0.59 um. The main one is 0.59 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.2 | air | 0.161 |  |
| 2 | sphere | -1.895 | 1.004 | COC | 0.2416 |  |
| 3 | sphere | -0.752 | 0.05 | air | 0.5083 | conic |
| 4 | sphere | 1.732 | 1.938 | COC | 0.5342 | conic |
| 5 | even asphere | -1.646 | 2.437 | air | 0.456 | stop, asphere |
| 6 | sphere | -0.669 | 1 | COC | 0.3942 |  |
| 7 | sphere | -1.507 | 2.414 | air | 0.6194 | conic |
| 8 | sphere | infinity |  |  | 0.847 | image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.226 | 0 | 0 | 0 |
| 4 | -2.568 | 0 | 0 | 0 |
| 5 | 0 | 2.32E-02 | 2.57E-02 | -8.7E-03 |
| 7 | 1.01 | 0 | 0 | 0 |

| material | 0.59 um |
|---|---|
| BK7 | 1.5166987 |
| COC | 1.5336176 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, magnitude | chief ray of a small object height, at the given image plane | 7 |  | 0.51 | printed | text before table 1 |
| zemax_f | focal length, magnitude, in the image medium |  | 0.7798751 | mm | 0.00078 | zemax | Liang2006a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | -3.109099 | mm | 0.00311 | zemax | Liang2006a.txt |
| zemax_mag | paraxial magnification, magnitude |  | 7.136755 |  | 0.0143 | zemax | Liang2006a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.8469775 | mm | 0.00847 | zemax | Liang2006a.txt |

## Printed but not compared

- RMS spot radii of table 1 (1.75, 2.446, 2.763 and 3.153 um at object heights 0, 0.07, 0.1 and
  0.12 mm). They are for NA 0.6 and the wavelengths 585, 590 and 595 nm. The LensLibrary file has NA
  0.4 and one wavelength, and the patent does not give the dispersion of the plastic.
- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Liang2006a.zmx` and
  `prescription_files/Liang2006a.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The magnification of 7 is compared at the given image plane. The Zemax magnification is that of the
  paraxial image, which lies in another plane (2.457 behind the last surface, not 2.414).
- A second AI compared the numbers with the source and corrected: meaning and place of the printed magnification.
