# Wide-angle lens, 2 elements, 103.154 mm, f/20 (Smith1992a)

- lens: LensLibrary/Smith1992a
- source: LensLibrary
- example: LensLibrary design Smith1992a
- type: wide-angle lens
- elements: 2
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 103.154
- f_number: 20
- half_field_deg: 67
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A Hypergon type wide-angle lens from W. J. Smith, Modern Lens Design, 1992: two thin menisci around
the stop.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 3.
- F-number 20 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 33.5, 67.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 6, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 8.57 | 2.2 | BK1 | 8.483 |  |
| 2 | 8.63 | 6.9 | air | 7.969 |  |
| 3 | infinity | 6.9 | air | 2.249 | stop |
| 4 | -8.63 | 2.2 | BK1 | 7.963 |  |
| 5 | -8.57 | 92.92476078 | air | 8.48 | to the image |
| 6 | infinity |  |  | 243.2 | image |

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| BK1 | 1.5156636 | 1.510091 | 1.5076263 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 103.1537 | mm | 0.103 | zemax | Smith1992a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 92.92476 | mm | 0.0929 | zemax | Smith1992a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 243.1508 | mm | 2.43 | zemax | Smith1992a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Smith1992a.zmx` and
  `prescription_files/Smith1992a.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
