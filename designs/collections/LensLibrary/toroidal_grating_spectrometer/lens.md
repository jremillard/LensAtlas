# Spectrometer, 1 element (toroidal_grating_spectrometer)

- lens: LensLibrary/toroidal_grating_spectrometer
- source: LensLibrary
- example: LensLibrary design toroidal_grating_spectrometer
- type: spectrometer
- elements: 1
- surfaces: toroidal grating, mirror, tilted and decentered
- materials: mirror
- configurations: 1
- object: finite
- numerical_aperture: 0.05 at the object
- object_field_mm: 0
- wavelength_um: 0.45, 0.55, 0.65
- reading: LensLibrary

## Description

A spectrometer with one concave toroidal grating.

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

- Object at a distance of 400 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.05.
- Fields, object height in mm, in y: 0.
- Wavelengths: 0.45, 0.55, 0.65 um. The main one is 0.55 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  | y-offset |
| 2 | toroidal grating | y: -400, x: -389.9765716 | 0 | mirror | 30 | collimator, stop, 400 lines/mm, order 1 |
| 3 | coordinate break |  | -400 |  |  | undo y-offset |
| 4 | coordinate break |  | 20.8025012 |  |  | grating tilt/decent |
| 5 | coordinate break |  | 0 |  |  | detector tilt |
| 6 | sphere | infinity |  |  | 20.67 | detector, image |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 3 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 90.21016049 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 12.70903299 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 20.66772 | mm | 0.207 | zemax | toroidal_grating_spectrometer_prescription.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files
  `zemax_files/toroidal_grating_spectrometer.zmx` and
  `prescription_files/toroidal_grating_spectrometer_prescription.txt`. They were converted by a
  script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
