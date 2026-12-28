# Spectrometer, 3 elements (prism_spect)

- lens: LensLibrary/prism_spect
- source: LensLibrary
- example: LensLibrary design prism_spect
- type: spectrometer
- elements: 3
- surfaces: ideal lens, tilted and decentered
- materials: catalog glass
- configurations: 1
- object: finite
- object_field_mm: 0
- wavelength_um: 0.45, 0.55, 0.65
- reading: LensLibrary

## Description

A prism spectrometer with two ideal lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- "ideal lens" is a perfect thin lens with the given focal length.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 20.
- Fields, object height in mm, in y: 0.
- Wavelengths: 0.45, 0.55, 0.65 um. The main one is 0.55 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | ideal lens | infinity | 10 | air | 10 | stop, focal length 100 |
| 2 | coordinate break |  | 0 |  |  |  |
| 3 | sphere | infinity | 10 | SF66 | 10.4 |  |
| 4 | coordinate break |  | 0 |  |  |  |
| 5 | sphere | infinity | 0 | air | 12.82 |  |
| 6 | coordinate break |  | 15 |  |  |  |
| 7 | ideal lens | infinity | 100 | air | 10.08 | focal length 100 |
| 8 | sphere | infinity |  |  | 3.588 | image |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 16 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -32 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 51.22889874 | 0 | 0 | decenter first |

| material | 0.45 um | 0.55 um | 0.65 um |
|---|---|---|---|
| SF66 | 1.9731532 | 1.9321433 | 1.9112953 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 3.587852 | mm | 0.0359 | zemax | prism_spect_prescription.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/prism_spect.zmx` and
  `prescription_files/prism_spect_prescription.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
