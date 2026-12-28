# Camera lens, 6 elements, 100 mm, f/2

- lens: US1998704A/library-a
- source: US1998704A
- example: LensLibrary design 1998704a
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 6.84
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A fast photographic lens by Ludwig Bertele, of the Sonnar family, from the patent "Photographic
objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 4.56, 6.84.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 11, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 57 | 8 | 1.6185 / 60.5 | 28.55 |  |
| 2 | 146.3 | 0.4 | air | 27.69 |  |
| 3 | 36.2 | 10 | 1.6711 / 47.3 | 24.98 |  |
| 4 | 110 | 6 | 1.4645 / 65.7 | 23.55 |  |
| 5 | -300 | 6.8 | 1.689 / 31.2 | 21.89 |  |
| 6 | 23.7 | 7 | air | 15.34 |  |
| 7 | infinity | 8 | air | 14.94 | stop |
| 8 | 200 | 2 | 1.5647 / 55.8 | 15.86 |  |
| 9 | 30.7 | 12 | 1.6711 / 47.3 | 16.08 |  |
| 10 | -152.64 | 48.36597529 | air | 16.05 | to the image |
| 11 | infinity |  |  | 12.1 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.6185 / 60.5 | 1.6255984 | 1.618502 | 1.6153794 |
| 1.6711 / 47.3 | 1.6810442 | 1.6711028 | 1.6668618 |
| 1.4645 / 65.7 | 1.4693909 | 1.4645014 | 1.4623237 |
| 1.689 / 31.2 | 1.7046536 | 1.6890043 | 1.6825794 |
| 1.5647 / 55.8 | 1.5717504 | 1.564702 | 1.5616344 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 100.0295 | mm | 0.1 | zemax | 1998704a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 48.36598 | mm | 0.0484 | zemax | 1998704a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 12.098765 | mm | 0.121 | zemax | 1998704a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/1998704a.zmx` and
  `prescription_files/1998704a.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- A second AI compared the numbers with the source and found no mistake.
