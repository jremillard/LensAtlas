# Camera lens, 3 elements, 52.0365 mm, f/3.5 (Smith1998a)

- lens: LensLibrary/Smith1998a
- source: LensLibrary
- example: LensLibrary design Smith1998a
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 52.0365
- f_number: 3.5
- half_field_deg: 22.6
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A Cooke triplet from W. J. Smith, 1998.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 6.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 11.3, 22.6.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 4 | air | 14.48 |  |
| 2 | 21.74267 | 3.5 | LAFN21 | 11.46 |  |
| 3 | 400.8834 | 4.321867 | air | 11.26 |  |
| 4 | -43.54159 | 1.5 | SF53 | 6.844 |  |
| 5 | 20.87459 | 2 | air | 6.139 |  |
| 6 | infinity | 4.854339 | air | 5.937 | stop |
| 7 | 165.5048 | 3 | LAFN21 | 9.1 |  |
| 8 | -30.5771 | 41.57679 | air | 9.477 |  |
| 9 | infinity | 0 | air | 21.79 | to the image |
| 10 | infinity |  |  | 21.79 | image |

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| LAFN21 | 1.7999198 | 1.7883089 | 1.7833135 |
| SF53 | 1.7463473 | 1.7283009 | 1.7209592 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 52.03654 | mm | 0.052 | zemax | Smith1998a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 21.789865 | mm | 0.218 | zemax | Smith1998a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Smith1998a.zmx` and
  `prescription_files/Smith1998a.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
