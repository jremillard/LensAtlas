# Spectrometer, 7 elements (echelle_spect_amici1)

- lens: LensLibrary/echelle_spect_amici1
- source: LensLibrary
- example: LensLibrary design echelle_spect_amici1
- type: spectrometer
- elements: 7
- surfaces: grating, ideal lens, mirror, tilted and decentered
- materials: catalog glass, mirror
- configurations: 3
- object: infinity
- half_field_deg: 0
- wavelength_um: 0.45, 0.55, 0.65, 0.75, 0.85
- reading: LensLibrary

## Description

An echelle spectrometer with a cross-dispersing double Amici prism and ideal lenses.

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
- Wavelengths: 0.45, 0.55, 0.65, 0.75, 0.85 um. The main one is 0.65 um.
- Image: surface 21, plane.

| position | entrance pupil diameter | half field (deg) |
|---|---|---|
| 1 | 10 | 0 |
| 2 | 10 | 0 |
| 3 | 10 | 0 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 25 | air | 5 |  |
| 2 | ideal lens | infinity | 100 | air | 5 | focal length 100 |
| 3 | sphere | infinity | 200 | air | 5 | slit |
| 4 | ideal lens | infinity | 10 | air | 10 | stop, focal length 200 |
| 5 | coordinate break |  | 0 |  |  | prism_front |
| 6 | sphere | infinity | 25 | N-LAK22 | 10.79 |  |
| 7 | coordinate break |  | 0 |  |  |  |
| 8 | coordinate break |  | 0 |  |  |  |
| 9 | sphere | infinity | 25 | SF66 | 19.59 |  |
| 10 | coordinate break |  | 0 |  |  |  |
| 11 | sphere | infinity | 9 | N-LAK22 | 23.31 |  |
| 12 | coordinate break |  | 0 |  |  |  |
| 13 | coordinate break |  | 0 |  |  |  |
| 14 | sphere | infinity | 15 | air | 10.7 |  |
| 15 | coordinate break |  | 185 |  |  |  |
| 16 | coordinate break |  | 0 |  |  |  |
| 17 | grating | infinity | 0 | mirror | 50 | echelle, 25 lines/mm, order -55 |
| 18 | coordinate break |  | -150 |  |  |  |
| 19 | coordinate break |  | 0 |  |  |  |
| 20 | ideal lens | infinity | -150 | air | 80.21 | focal length 150 |
| 21 | sphere | infinity |  |  | 45.99 | image |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 22 | 0 | decenter first |
| 7 | 0 | 0 | 0 | -22 | 0 | decenter first |
| 8 | -5.729768088 | 0 | 0 | -48.475 | 0 | decenter first |
| 10 | 26.33833065 | 0 | 0 | 96.95 | 0 | decenter first |
| 12 | -17.94194584 | 0 | 0 | -48.475 | 0 | decenter first |
| 13 | 0 | 0 | 0 | -22 | 0 | decenter first |
| 15 | 3.127079924 | 0 | 0 | 22 | 0 | decenter first |
| 16 | -33.36708404 | 0 | 40 | 0 | 0 | decenter first |
| 18 | 0 | 0 | -18.24689807 | 0 | 0 | decenter first |
| 19 | -27.08806582 | 7.486272039 | 2.857174584 | 10.22409681 | 0 | decenter first |

| material | 0.45 um | 0.55 um | 0.65 um | 0.75 um | 0.85 um |
|---|---|---|---|---|---|
| N-LAK22 | 1.6635932 | 1.6536179 | 1.6478788 | 1.6441405 | 1.6414575 |
| SF66 | 1.9731532 | 1.9321433 | 1.9112953 | 1.8989215 | 1.8908261 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_h | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of surface 21, all fields and wavelengths |  | 45.992255 | mm | 0.46 | zemax | echelle_spect_amici1_prescription.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/echelle_spect_amici1.zmx` and
  `prescription_files/echelle_spect_amici1_prescription.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
