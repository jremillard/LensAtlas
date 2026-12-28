# Spectrometer, 2 elements, f/1.5 (Montero-Orille2011)

- lens: LensLibrary/Montero-Orille2011
- source: LensLibrary
- example: LensLibrary design Montero-Orille2011
- type: spectrometer
- elements: 2
- surfaces: sphere, grating, mirror
- materials: catalog glass, mirror
- configurations: 1
- object: finite
- f_number: 1.5
- object_field_mm: 0
- wavelength_um: 0.4, 0.7, 1, 1.35, 1.7
- reading: LensLibrary

## Description

A Dyson spectrometer: a thick lens and a concave grating.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Gratings: the lines are parallel to x and equally spaced along y. The order has the sign of Zemax:
  sin(out) - sin(in) = order x wavelength x line density, both angles in the YZ plane.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 62.298 from surface 1, in a medium BK7.
- Stop: surface 2.
- F-number 1.5 (focal length divided by entrance pupil diameter). The focal length is 5160.088, so the
  entrance pupil has a diameter of 3440.058. It lies 15860.92 in front of surface 1. The numerical
  aperture at the object is 0.1657.
- Rays are not aimed at the real stop. They go to the paraxial entrance pupil.
- Fields, object height in mm, in y: 0.
- Wavelengths: 0.4, 0.7, 1, 1.35, 1.7 um. The main one is 0.4 um.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | -62.298 | 118.7 | air | 22 |  |
| 2 | grating | -180.988 | -118.7 | mirror | 19.59 | stop, 63.29 lines/mm, order 1 |
| 3 | sphere | -62.298 | -62.28493462 | BK7 | 22 | to the image |
| 4 | sphere | infinity |  |  | 12.99 | image |

| material | 0.4 um | 0.7 um | 1 um | 1.35 um | 1.7 um |
|---|---|---|---|---|---|
| BK7 | 1.5308485 | 1.513064 | 1.5075022 | 1.5031007 | 1.4987249 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 12.993855 | mm | 0.13 | zemax | Montero-Orille2011.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Montero-Orille2011.zmx` and
  `prescription_files/Montero-Orille2011.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and corrected: added the entrance pupil. The
  F-number alone is misleading, because the spectrometer images 1:1 and works at f/3.
