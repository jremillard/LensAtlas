# Schlieren system, 2 elements (schlieren_system)

- lens: LensLibrary/schlieren_system
- source: LensLibrary
- example: LensLibrary design schlieren_system
- type: schlieren system
- elements: 2
- surfaces: sphere, mirror, tilted and decentered
- materials: mirror
- configurations: 1
- object: finite
- half_field_deg: 0
- wavelength_um: 0.45, 0.55, 0.65
- reading: LensLibrary

## Description

A schlieren imaging system with two concave mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 1524 from surface 1.
- Stop: surface 2.
- The stop, surface 2, has a fixed semi-diameter of 152 and sets the beam.
- Fields, field angle in deg, in y: 0.
- Wavelengths: 0.45, 0.55, 0.65 um. The main one is 0.55 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |  |
| 2 | sphere | -3048 | -1524 | mirror | 152 | stop |
| 3 | coordinate break |  | 0 |  |  |  |
| 4 | sphere | infinity | -1524 | air | 152.5 |  |
| 5 | coordinate break |  | 0 |  |  |  |
| 6 | sphere | 3048 | 1524 | mirror | 152 |  |
| 7 | coordinate break |  | 0 |  |  | to the image |
| 8 | sphere | infinity |  |  | 1.81 | image |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -4.5 | 0 | 0 | decenter first |
| 3 | 0 | -119.9414012 | 0 | 0 | 0 | decenter first |
| 5 | 0 | -119.9414012 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -119.9414012 | 4.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 1.810459 | mm | 0.0181 | zemax | schlieren_system.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/schlieren_system.zmx` and
  `prescription_files/schlieren_system.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
