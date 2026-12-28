# Spectrometer, 4 elements (czt_spectCC)

- lens: LensLibrary/czt_spectCC
- source: LensLibrary
- example: LensLibrary design czt_spectCC
- type: spectrometer
- elements: 4
- surfaces: sphere, toroid or cylinder, grating, mirror, tilted and decentered
- materials: catalog glass, mirror
- configurations: 1
- object: finite
- numerical_aperture: 0.05 at the object
- object_field_mm: 0
- wavelength_um: 0.45, 0.55, 0.65
- reading: LensLibrary

## Description

A Czerny-Turner spectrometer with a cylindrical lens that corrects the astigmatism.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. "infinity" in one of them
  is a cylinder.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Gratings: the lines are parallel to x and equally spaced along y. The order has the sign of Zemax:
  sin(out) - sin(in) = order x wavelength x line density, both angles in the YZ plane.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.05.
- Fields, object height in mm, in y: 0.
- Wavelengths: 0.45, 0.55, 0.65 um. The main one is 0.55 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 181.161 | air |  |  |
| 2 | coordinate break |  | 0 |  |  | y-offset |
| 3 | sphere | -400 | 0 | mirror | 25 | collimator, aperture decentered by (0, -60) |
| 4 | coordinate break |  | -166.161 |  |  | undo y-offset |
| 5 | coordinate break |  | 0 |  |  | grating tilt/decent |
| 6 | grating | infinity | 0 | mirror | 25 | flat grating, stop, 600 lines/mm, order -1 |
| 7 | coordinate break |  | 166.161 |  |  | untilt from grating |
| 8 | coordinate break |  | 0 |  |  | decent to chief ray |
| 9 | coordinate break |  | 0 |  |  | y-offset |
| 10 | sphere | -400 | 0 | mirror | 25 | re-imager, aperture decentered by (0, 60) |
| 11 | coordinate break |  | -147.6397896 |  |  | decent to chief ray |
| 12 | toroid | y: infinity, x: infinity | -3.54 | N-BK7 | 16.73 | LJ1363L1, rectangular aperture, half widths 25 x 20 |
| 13 | toroid | y: -206.72, x: infinity | 0 | air | 16.62 | rectangular aperture, half widths 25 x 20 |
| 14 | sphere | infinity | -83.7239501 | air | 16.62 | to the image |
| 15 | sphere | infinity |  |  | 17.04 | detector, image |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 60 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -60 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 50.20104353 | -10 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 10 | 0 | 0 | decenter first |
| 8 | 0 | 51.91315389 | 0 | 0 | 0 | decenter first |
| 9 | 0 | -60 | 0 | 0 | 0 | decenter first |
| 11 | 0 | 58.61257294 | 0 | 0 | 0 | decenter first |

| material | 0.45 um | 0.55 um | 0.65 um |
|---|---|---|---|
| N-BK7 | 1.5253195 | 1.5185224 | 1.5145203 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 17.036505 | mm | 0.17 | zemax | czt_spectCC.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/czt_spectCC.zmx` and
  `prescription_files/czt_spectCC.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
