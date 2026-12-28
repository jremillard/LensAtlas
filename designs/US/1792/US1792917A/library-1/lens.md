# Camera lens, 6 elements, 100 mm, f/4.5

- lens: US1792917A/library-1
- source: US1792917A
- example: LensLibrary design 1792917
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 32.5
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A photographic objective by Willy Merte of Zeiss, from the patent "Photographic objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 6.
- F-number 4.5 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 21, 32.5.
- Vignetting factors as in Zemax (a ray at Py of the pupil goes through VDY + Py (1 - VCY), one at Px
  through Px (1 - VCX)), used only for `zemax_ih`: at 21 deg VDY 0.0212309, VCX 0.000359571, VCY 0.262125; at 32.5 deg VDY -0.00934266, VCX 0.121666, VCY 0.561997.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 25.9 | 5.12 | 1.61087 / 55.8 | 12 |  |
| 2 | -96.1 | 2.31 | 1.53994 / 47.4 | 12 |  |
| 3 | 18.41 | 0.75 | air | 9.708 |  |
| 4 | 23.78 | 3.48 | 1.56064 / 61.1 | 9.71 |  |
| 5 | 35.54 | 2.9 | air | 9.341 |  |
| 6 | infinity | 2.8 | air | 9.234 | stop |
| 7 | -33.12 | 3.96 | 1.56064 / 61.1 | 9.137 |  |
| 8 | -22.74 | 1.57 | air | 9.339 |  |
| 9 | -18.14 | 1.88 | 1.53994 / 47.4 | 9.201 |  |
| 10 | 77.38 | 5.56 | 1.61087 / 55.8 | 12 |  |
| 11 | -25.37 | 86.82209917 | air | 12 | to the image |
| 12 | infinity |  |  | 63.81 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| surface | Zemax file | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|---|
| 1 | 1.61087 / 55.8 | 1.6184968 | 1.6108722 | 1.6075537 |
| 2 | 1.54 / 47.4 | 1.5479841 | 1.5400022 | 1.5365963 |
| 4 | 1.561 / 61.1 | 1.5673726 | 1.5610018 | 1.5581945 |
| 7 | 1.56 / 61.1 | 1.5663612 | 1.5600018 | 1.5571995 |
| 9 | 1.54 / 47.4 | 1.5479841 | 1.5400022 | 1.5365963 |
| 10 | 1.61087 / 55.8 | 1.6184968 | 1.6108722 | 1.6075537 |

The Zemax file rounds some indices of the patent. This table has its index and Abbe number, and the refractive
index at each wavelength from the Zemax report. Use these indices for the values with `zemax_`, and only for
them.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium | indices of the Zemax file | 100.246 | mm | 0.1 | zemax | 1792917.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity | indices of the Zemax file | 86.8221 | mm | 0.0868 | zemax | 1792917.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths | indices of the Zemax file | 63.8082 | mm | 0.638 | zemax | 1792917.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/1792917.zmx` and
  `prescription_files/1792917.txt`. They were converted by a script.
- Radii and thicknesses agree with the table of the patent. The distance to the image is the paraxial one of
  the Zemax file; the patent does not give it.
- A second AI compared the numbers with the source and corrected: indices of the glasses. The patent has
  1.53994 for lenses II and V and 1.56064 for lenses III and IV. The Zemax file has 1.54, 1.561 and 1.56.
