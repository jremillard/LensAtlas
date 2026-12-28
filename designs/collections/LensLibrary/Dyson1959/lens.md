# Relay, Dyson type, 2 elements, f/0.5 (Dyson1959)

- lens: LensLibrary/Dyson1959
- source: LensLibrary
- example: LensLibrary design Dyson1959
- type: relay, Dyson type
- elements: 2
- surfaces: sphere, mirror
- materials: catalog glass, mirror
- configurations: 1
- object: finite
- f_number: 0.5
- object_field_mm: 4
- wavelength_um: 0.253
- reading: LensLibrary

## Description

A unit-magnification system after J. Dyson, 1959: one thick lens and one concave mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 35.9 from surface 1, in a medium F_SILICA.
- Stop: surface 2.
- F-number 0.5 (focal length divided by entrance pupil diameter).
- Fields, object height in mm, in y: 0, 2, 4.
- Wavelengths: 0.253 um. The main one is 0.253 um.
- Image: surface 4, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | -35.92906 | 64.1 | air | 20 |  |
| 2 | -100 | -64.1 | mirror | 31.55 | stop |
| 3 | -35.92906 | -35.91951355 | F_SILICA | 20 | to the image |
| 4 | infinity |  |  | 4.009 | image |

| material | 0.253 um |
|---|---|
| F_SILICA | 1.50585 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_mag | paraxial magnification, magnitude |  | 1.000019 |  | 0.002 | zemax | Dyson1959.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 4.0086845 | mm | 0.0401 | zemax | Dyson1959.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Dyson1959.zmx` and
  `prescription_files/Dyson1959.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
