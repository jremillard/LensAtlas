# Microscope objective, 5 elements, 100 mm, f/3.33

- lens: US1791276A/library-1
- source: US1791276A
- example: LensLibrary design 1791276
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.33
- half_field_deg: 10
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A microscope objective, from the patent "Microscope objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter 30.
- Fields, field angle in deg, in y: 0, 5, 10.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 11, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 101 | 16 | 1.62 / 36.3 | 30.12 |  |
| 2 | -258 | 1 | air | 27.87 |  |
| 3 | infinity | 6 | 1.6073 / 59.5 | 26.68 |  |
| 4 | 33.19 | 99.5 | air | 22.54 |  |
| 5 | 120.1 | 14 | 1.6073 / 59.5 | 29.73 |  |
| 6 | -113 | 0 | air | 29.42 |  |
| 7 | 387 | 7 | 1.7174 / 29.5 | 28.15 |  |
| 8 | 59.28 | 4 | air | 26.14 |  |
| 9 | 87.1 | 14 | 1.5163 / 64 | 26.3 |  |
| 10 | -118.1 | 164.3607986 | air | 25.92 | stop |
| 11 | infinity |  |  | 17.96 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.62 / 36.3 | 1.6320639 | 1.6200033 | 1.614991 |
| 1.6073 / 59.5 | 1.6143921 | 1.607302 | 1.6041894 |
| 1.7174 / 29.5 | 1.7346586 | 1.7174047 | 1.7103499 |
| 1.5163 / 64 | 1.5218875 | 1.5163016 | 1.5138235 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 99.7618 | mm | 0.0998 | zemax | 1791276.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 164.3608 | mm | 0.164 | zemax | 1791276.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 17.95825 | mm | 0.18 | zemax | 1791276.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/1791276.zmx` and
  `prescription_files/1791276.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The order of the surfaces is the reverse of the patent, so the image here is the object of the
  microscope. The aperture and the field are those of the Zemax file, not of the patent.
- The table of the patent prints r4 = -387.00, the drawing +387.00. The table is right: it gives the
  focal length of 100, the other sign gives 237. It is the radius of surface 7 here.
- A second AI compared the numbers with the source and found no mistake.
