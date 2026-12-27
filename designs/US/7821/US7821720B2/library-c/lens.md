# Endoscope objective, 6 elements, 1.28 mm, f/2.84

- lens: US7821720B2/library-c
- source: US7821720B2
- example: LensLibrary design 7821720c
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.28
- f_number: 2.84
- half_field_deg: 75
- wavelength_um: 0.55
- reading: LensLibrary

## Description

A very wide endoscope objective with a large aperture, from the patent "Endoscope objective lens
with large entrance pupil diameter and high numerical aperture".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter 0.45.
- Fields, field angle in deg, in y: 0, 25, 50, 75.
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 10 | 0.25 | air | 1.854 |  |
| 2 | 9.8 | 0.323 | 1.743 / 79.8 | 1.263 |  |
| 3 | 0.99 | 0.226 | air | 0.7663 |  |
| 4 | 1.95491 | 0.3 | 1.755 / 20.1 | 0.7571 |  |
| 5 | 18.8461 | 0.33 | air | 0.675 |  |
| 6 | infinity | 0.1 | air | 0.2864 | stop |
| 7 | -1.74834 | 0.878 | 1.743 / 97.2 | 0.3749 |  |
| 8 | -1.18107 | 0.1 | air | 0.8067 |  |
| 9 | 2.60415 | 1.283 | 1.64 / 63.9 | 1.23 |  |
| 10 | -1.33195 | 0.4 | 1.755 / 20.1 | 1.237 |  |
| 11 | -3.56468 | 0.2 | air | 1.413 |  |
| 12 | infinity | 1.5 | 1.458 / 50 | 1.415 |  |
| 13 | infinity | 0.11 | air | 1.421 | to the image |
| 14 | infinity |  |  | 1.421 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.55 um |
|---|---|
| 1.743 / 79.8 | 1.7450042 |
| 1.755 / 20.1 | 1.7629203 |
| 1.743 / 97.2 | 1.7446552 |
| 1.64 / 63.9 | 1.6421442 |
| 1.458 / 50 | 1.4599516 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.28 | mm | 0.00512 | printed | text |
| f_2_5 | focal length of surfaces 2-5 in air |  | -3.66 | mm | 0.0293 | printed | text |
| f_7_13 | focal length of surfaces 7-13 in air |  | 1.45 | mm | 0.0116 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 1.277313 | mm | 0.00128 | zemax | 7821720c.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 0.08568131 | mm | 0.000255 | zemax | 7821720c.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 1.4211515 | mm | 0.0142 | zemax | 7821720c.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7821720c.zmx` and
  `prescription_files/7821720c.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
