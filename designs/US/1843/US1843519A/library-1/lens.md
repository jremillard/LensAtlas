# Projection lens, 4 elements, 100 mm, f/2.2

- lens: US1843519A/library-1
- source: US1843519A
- example: LensLibrary design 1843519
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.2
- half_field_deg: 8
- wavelength_um: 0.55
- reading: LensLibrary

## Description

A fast lens for cinema projection with a small field, from the patent "Projection objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 5, 8.
- Vignetting factors as in Zemax (a ray at Py of the pupil goes through VDY + Py (1 - VCY), one at Px
  through Px (1 - VCX)), used only for `zemax_ih`: at 8 deg VDY -0.167563, VCX 0.00835788, VCY 0.16758.
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 7, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 73.65 | 12 | 1.511 / 60.6 | 27.25 | stop |
| 2 | -73.65 | 3.5 | 1.62 / 36.3 | 27.25 |  |
| 3 | infinity | 73.32 | air | 22.27 |  |
| 4 | 67.4 | 11 | 1.511 / 60.6 | 19.5 |  |
| 5 | -38 | 2.5 | 1.62 / 36.3 | 19.5 |  |
| 6 | -155 | 44.43682038 | air | 19.5 | to the image |
| 7 | infinity |  |  | 14 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.55 um |
|---|---|
| 1.511 / 60.6 | 1.5128032 |
| 1.62 / 36.3 | 1.6236218 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 99.97499 | mm | 0.1 | zemax | 1843519.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 44.43682 | mm | 0.0444 | zemax | 1843519.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 14.000655 | mm | 0.14 | zemax | 1843519.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/1843519.zmx` and
  `prescription_files/1843519.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The patent prints r4 = 67.37 and the indices 1.5111 and 1.6199. The Zemax file has rounded them. The
  focal length changes by less than 0.1%.
- The example of the patent has an aperture ratio of 1:1.9. Here it is F/2.2, as in the Zemax file.
- A second AI compared the numbers with the source and found no mistake.
