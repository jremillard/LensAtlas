# Spectrometer, 5 elements (dblamici_prism_spect2)

- lens: LensLibrary/dblamici_prism_spect2
- source: LensLibrary
- example: LensLibrary design dblamici_prism_spect2
- type: spectrometer
- elements: 5
- surfaces: ideal lens, tilted and decentered
- materials: catalog glass
- configurations: 1
- object: finite
- object_field_mm: 0
- wavelength_um: 0.45, 0.55, 0.65
- reading: LensLibrary

## Description

A spectrometer with a double Amici prism between two ideal lenses.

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
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | ideal lens | infinity | 10 | air | 10 | stop, focal length 100 |
| 2 | coordinate break |  | 0 |  |  |  |
| 3 | sphere | infinity | 25 | N-LAK34 | 10.79 | rectangular aperture, half widths 14 x 14 |
| 4 | coordinate break |  | 0 |  |  |  |
| 5 | coordinate break |  | 0 |  |  |  |
| 6 | sphere | infinity | 25 | SF66 | 20 | rectangular aperture, half widths 22 x 22 |
| 7 | coordinate break |  | 0 |  |  |  |
| 8 | sphere | infinity | 14 | N-LAK34 | 20.69 | rectangular aperture, half widths 22 x 22 |
| 9 | coordinate break |  | 0 |  |  |  |
| 10 | coordinate break |  | 0 |  |  |  |
| 11 | sphere | infinity | 15 | air | 12.17 | rectangular aperture, half widths 16 x 16 |
| 12 | coordinate break |  | 0 |  |  |  |
| 13 | ideal lens | infinity | 100 | air | 13.12 | focal length 100 |
| 14 | sphere | infinity |  |  | 7.502 | image |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 22 | 0 | 0 | decenter first |
| 4 | 0 | 0 | -22 | 0 | 0 | decenter first |
| 5 | 0 | 5.420132213 | -48.49471271 | 0 | 0 | decenter first |
| 7 | 0 | -29.14033187 | 96.98942543 | 0 | 0 | decenter first |
| 9 | 0 | 20.24693838 | -48.49471271 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -16 | 0 | 0 | decenter first |
| 12 | 0 | -4.301180786 | 16 | 0 | 0 | decenter first |

| material | 0.45 um | 0.55 um | 0.65 um |
|---|---|---|---|
| N-LAK34 | 1.7434369 | 1.7320174 | 1.7254127 |
| SF66 | 1.9731532 | 1.9321433 | 1.9112953 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 7.50214 | mm | 0.075 | zemax | dblamici_prism2_spect_prescription.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/dblamici_prism_spect2.zmx` and
  `prescription_files/dblamici_prism2_spect_prescription.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- The Zemax report says that its catalog replaced SF66 by N-SF66. The indices above are the ones it used.
- A second AI compared the numbers with the source and found no mistake.
