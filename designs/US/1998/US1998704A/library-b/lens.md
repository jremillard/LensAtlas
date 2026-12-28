# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US1998704A/library-b
- source: US1998704A
- example: LensLibrary design 1998704b
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 9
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
- Stop: surface 6.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 6, 9.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 43.5 | 7 | 1.6711 / 47.3 | 20.88 |  |
| 2 | 94.88 | 0.4 | air | 19.73 |  |
| 3 | 24.92 | 10.6 | 1.54 / 59.6 | 17.61 |  |
| 4 | -162.9 | 1.4 | 1.6398 / 34.6 | 16.2 |  |
| 5 | 19.1 | 6 | air | 12.65 |  |
| 6 | infinity | 7.2 | air | 12.27 | stop |
| 7 | -242.84 | 2 | 1.4645 / 65.7 | 13.41 |  |
| 8 | 37.12 | 15.1 | 1.6711 / 47.3 | 14.08 |  |
| 9 | -138.3 | 57.67132216 | air | 14.77 | to the image |
| 10 | infinity |  |  | 16.36 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.6711 / 47.3 | 1.6810442 | 1.6711028 | 1.6668618 |
| 1.54 / 59.6 | 1.5462951 | 1.5400018 | 1.5372383 |
| 1.6398 / 34.6 | 1.6528764 | 1.6398036 | 1.6343926 |
| 1.4645 / 65.7 | 1.4693909 | 1.4645014 | 1.4623237 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 100.4448 | mm | 0.1 | zemax | 1998704b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 57.67132 | mm | 0.0577 | zemax | 1998704b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 16.35723 | mm | 0.164 | zemax | 1998704b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/1998704b.zmx` and
  `prescription_files/1998704b.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- A second AI compared the numbers with the source and found no mistake.
