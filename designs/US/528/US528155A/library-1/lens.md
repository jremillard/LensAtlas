# Camera lens, 6 elements, 240 mm, f/8

- lens: US528155A/library-1
- source: US528155A
- example: LensLibrary design 528155
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 240
- f_number: 8
- half_field_deg: 26.6
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A symmetric anastigmat by Emil von Höegh and Carl Paul Goerz, the Dagor type: two cemented triplets
around the stop, from the patent "Lens for optical purposes".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 5.
- F-number 8 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 17.7, 26.6.
- Vignetting factors as in Zemax (a ray at Py of the pupil goes through VDY + Py (1 - VCY), one at Px
  through Px (1 - VCX)), used only for `zemax_ih`: at 17.7 deg VDY 0.0105037, VCX 0, VCY 0.0774976; at 26.6 deg VDY 0.0354889, VCX 0.00065524, VCY 0.230734.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 45.835 | 7.334 | 1.6131 / 56.3 | 18 |  |
| 2 | -54.324 | 1.833 | 1.568 / 56 | 18 |  |
| 3 | 19.853 | 4.584 | 1.515 / 54.7 | 13.77 |  |
| 4 | 49.088 | 5.5 | air | 13.43 |  |
| 5 | infinity | 5.5 | air | 13.07 | stop |
| 6 | -49.088 | 4.584 | 1.515 / 54.7 | 13.43 |  |
| 7 | -19.853 | 1.833 | 1.568 / 56 | 13.77 |  |
| 8 | 54.324 | 7.334 | 1.6131 / 56.3 | 18 |  |
| 9 | -45.835 | 222.915804 | air | 18.22 | to the image |
| 10 | infinity |  |  | 121 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.6131 / 56.3 | 1.620684 | 1.6131022 | 1.6097985 |
| 1.568 / 56 | 1.5750653 | 1.568002 | 1.5649265 |
| 1.515 / 54.7 | 1.5215643 | 1.5150019 | 1.5121531 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 240 | mm | 0.96 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 239.8934 | mm | 0.24 | zemax | 0528155.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 222.9158 | mm | 0.223 | zemax | 0528155.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 120.993 | mm | 1.21 | zemax | 0528155.txt |

## Printed but not compared

- Distance of the focus for rays near the axis, D line: 223.275 mm. The table gives it with the indices of the
  patent (see the notes), but not with the rounded ones used here.
- Other numbers: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/528155.zmx` and
  `prescription_files/0528155.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The patent prints the indices 1.61310, 1.56804 and 1.51497 for the D line and 1.62683, 1.58182 and 1.52663 for
  the G' line, but no Abbe numbers. The library rounded two of them to 1.568 and 1.515, and the Zemax values need
  these. With the indices of the patent the focal length is 240.24 and the back focus 223.26.
- A second AI compared the numbers with the source and corrected: title of the patent in the description.
