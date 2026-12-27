# Spectrometer, 4 elements (echelle_spect_startpoint)

- lens: LensLibrary/echelle_spect_startpoint
- source: LensLibrary
- example: LensLibrary design echelle_spect_startpoint
- type: spectrometer
- elements: 4
- surfaces: grating, ideal lens, mirror, tilted and decentered
- materials: mirror
- configurations: 2
- object: infinity
- half_field_deg: 0
- wavelength_um: 0.45, 0.55, 0.65
- reading: LensLibrary

## Description

An echelle spectrometer with ideal lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- "ideal lens" is a perfect thin lens with the given focal length.
- Gratings: the lines are parallel to x and equally spaced along y. The order has the sign of Zemax:
  sin(out) - sin(in) = order x wavelength x line density, both angles in the YZ plane.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter 10.
- Fields, field angle in deg, in y: 0.
- Wavelengths: 0.45, 0.55, 0.65 um. The main one is 0.55 um.
- Image: surface 9, plane.

| position | entrance pupil diameter | half field (deg) |
|---|---|---|
| 1 | 10 | 0 |
| 2 | 10 | 0 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 25 | air | 5 |  |
| 2 | ideal lens | infinity | 100 | air | 5 | focal length 100 |
| 3 | sphere | infinity | 200 | air | 5 | slit |
| 4 | ideal lens | infinity | 200 | air | 10 | stop, focal length 200 |
| 5 | coordinate break |  | 0 |  |  |  |
| 6 | grating | infinity | 0 | mirror | 25 | 31.6 lines/mm, order -55 |
| 7 | coordinate break |  | -150 |  |  |  |
| 8 | ideal lens | infinity | -150 | air | 40.47 | focal length 150 |
| 9 | sphere | infinity |  |  | 28.86 | image |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 40 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -18.24689807 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_h | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of surface 9, all fields and wavelengths |  | 28.860865 | mm | 0.289 | zemax | echelle_spect_startpoint_prescription.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/echelle_spect_startpoint.zmx`
  and `prescription_files/echelle_spect_startpoint_prescription.txt`. They were converted by a
  script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
