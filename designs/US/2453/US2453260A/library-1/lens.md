# Camera lens, 3 elements, 100 mm, f/2.7

- lens: US2453260A/library-1
- source: US2453260A
- example: LensLibrary design 2453260
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.7
- half_field_deg: 14
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A three-element objective by Pestrecov, from the patent "Three element objective lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 5. The Zemax report was made without ray aiming: the rays of every field fill the
  paraxial entrance pupil.
- F-number 2.7 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 10, 14.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 8, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 40.94 | 8.74 | 1.617 / 55 | 24.4 |  |
| 2 | infinity | 11.05 | air | 24.11 |  |
| 3 | -55.65 | 2.78 | 1.649 / 33.8 | 17.52 |  |
| 4 | 39.75 | 3.815 | air | 15.59 |  |
| 5 | infinity | 3.815 | air | 15.54 | stop |
| 6 | 107.56 | 9.54 | 1.617 / 55 | 16.08 |  |
| 7 | -43.33 | 79.33564593 | air | 17.14 | to the image |
| 8 | infinity |  |  | 25.13 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.617 / 55 | 1.6248199 | 1.6170022 | 1.6136062 |
| 1.649 / 33.8 | 1.6625859 | 1.6490037 | 1.6433926 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 100.0044 | mm | 0.1 | zemax | 2453260.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 79.33565 | mm | 0.0793 | zemax | 2453260.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 25.130225 | mm | 0.251 | zemax | 2453260.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/2453260.zmx` and
  `prescription_files/2453260.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The patent does not give the field and the place of the stop. They are those of the Zemax file.
- A second AI compared the numbers with the source and found no mistake.
