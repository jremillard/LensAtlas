# Microscope objective, 8 elements, 1 mm, f/0.55

- lens: US4037934A/library-a
- source: US4037934A
- example: LensLibrary design 4037934a
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass, catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 0.55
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
- Stop: surface 1.
- F-number 0.55 (focal length divided by entrance pupil diameter).
- Fields, real image height in mm, in y: 0, 0.037, 0.0556.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 15, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | -7.543 | 0.764 | 1.487 / 84.5 | 0.9101 | stop |
| 2 | -1.212 | 0.17373 | 1.618 / 63.4 | 0.9392 |  |
| 3 | -5.787 | 0.069 | air | 1.025 |  |
| 4 | 8.101 | 0.933 | 1.618 / 63.4 | 1.059 |  |
| 5 | -16.383 | 0.78 | air | 1.093 |  |
| 6 | 1.396 | 1.077 | 1.4339 / 95.2 | 1.125 |  |
| 7 | -1.755 | 0.13878 | 1.74 / 28.3 | 1.125 |  |
| 8 | -21.33 | 0.15576 | air | 1.125 |  |
| 9 | 1.164 | 0.417 | 1.4339 / 95.2 | 0.9091 |  |
| 10 | 5.722 | 0.017 | air | 0.8865 |  |
| 11 | 0.591 | 0.59 | 1.774 / 49.4 | 0.5876 |  |
| 12 | 0.704 | 0.09556608624 | air | 0.3455 |  |
| 13 | infinity | 0.06 | N-BK7 | 0.2342 |  |
| 14 | infinity | 0.00002 | air | 0.182 | to the image |
| 15 | infinity |  |  | 0.1816 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| N-BK7 | 1.5223763 | 1.5168 | 1.5143223 |
| 1.487 / 84.5 | 1.4909333 | 1.4870012 | 1.4851722 |
| 1.618 / 63.4 | 1.6247543 | 1.6180019 | 1.6150105 |
| 1.4339 / 95.2 | 1.4369864 | 1.4339009 | 1.4324304 |
| 1.74 / 28.3 | 1.7585727 | 1.7400051 | 1.732435 |
| 1.774 / 49.4 | 1.7849651 | 1.7740031 | 1.7693034 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | text |
| fii_fi | fII/fI, focal length of the rear group (surfaces 1-5) over that of the front group (surfaces 6-12, towards the object of the microscope) |  | 17.6 |  | 0.176 | printed | embodiment 1 |
| zemax_f | focal length, magnitude, in the image medium |  | 1.001136 | mm | 0.001 | zemax | 4037934a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | -0.005920824 | mm | 0.0002 | zemax | 4037934a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.1815775 | mm | 0.00182 | zemax | 4037934a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/4037934a.zmx` and
  `prescription_files/4037934a.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- The patent prints 1.755 for the cemented radius (surface 7) in the description and 1.775 in the claim. The
  value of the description is used.
- A second AI compared the numbers with the source and found no mistake.
