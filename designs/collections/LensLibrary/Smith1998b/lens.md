# Camera lens, 4 elements, 52.032 mm, f/3.5 (Smith1998b)

- lens: LensLibrary/Smith1998b
- source: LensLibrary
- example: LensLibrary design Smith1998b
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 52.032
- f_number: 3.5
- half_field_deg: 22.6
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A Tessar from W. J. Smith, 1998.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 6. The Zemax report was made without ray aiming: the rays of every field fill the
  paraxial entrance pupil.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 11.3, 22.6.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 4 | air | 14.2 |  |
| 2 | 22.5851 | 3.5 | LAFN21 | 11.28 |  |
| 3 | 3174.661 | 4.005808 | air | 11.03 |  |
| 4 | -39.77737 | 1.5 | SF15 | 6.92 |  |
| 5 | 20.74764 | 2 | air | 6.204 |  |
| 6 | infinity | 4.06086 | air | 6.014 | stop |
| 7 | -502.9552 | 1.5 | F5 | 8.327 |  |
| 8 | 47.47455 | 3.5 | LAFN21 | 9.271 |  |
| 9 | -28.85977 | 42.58433 | air | 9.566 | to the image |
| 10 | infinity |  |  | 21.79 | image |

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| LAFN21 | 1.7999198 | 1.7883089 | 1.7833135 |
| SF15 | 1.7154602 | 1.6989513 | 1.6922146 |
| F5 | 1.6146123 | 1.6034203 | 1.5987453 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 52.03203 | mm | 0.052 | zemax | Smith1998b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 42.61322 | mm | 0.0426 | zemax | Smith1998b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 21.788925 | mm | 0.218 | zemax | Smith1998b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Smith1998b.zmx` and
  `prescription_files/Smith1998b.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
