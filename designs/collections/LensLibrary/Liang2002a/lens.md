# Endoscope objective, 8 elements (Liang2002a)

- lens: LensLibrary/Liang2002a
- source: LensLibrary
- example: LensLibrary design Liang2002a
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass, catalog glass
- configurations: 1
- object: finite
- object_field_mm: 0.5
- wavelength_um: 1.064
- reading: LensLibrary

## Description

A miniature objective for a confocal microendoscope, after C. Liang and others, 2002.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 5.63 from surface 1, in a medium 1.48 / 100.
- Stop: surface 9.
- The stop, surface 9, has a fixed semi-diameter of 1.8 and sets the beam.
- Rays are aimed at the stop, so it is filled for every field.
- Fields, object height in mm, in y: 0, 0.25, 0.5.
- Wavelengths: 1.064 um. The main one is 1.064 um.
- Image: surface 17, curved with radius -1.994.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 2.015 | BK7 | 1.799 |  |
| 2 | -3.616 | 0.097 | air | 2.102 |  |
| 3 | -17.86 | 2.143 | SF10 | 2.099 |  |
| 4 | -5.997 | 0.257 | air | 2.185 |  |
| 5 | 5.666 | 1.318 | SF10 | 1.972 |  |
| 6 | infinity | 0.52 | air | 1.708 |  |
| 7 | -3.181 | 2.31 | SF10 | 1.692 |  |
| 8 | 11.521 | 0.597 | air | 1.792 |  |
| 9 | -4.158 | 1.011 | SF10 | 1.8 | stop |
| 10 | -3.242 | 0.437 | air | 2.062 |  |
| 11 | infinity | 1 | SF10 | 2.206 |  |
| 12 | -7.331 | 0.05 | air | 2.252 |  |
| 13 | 3.2 | 0.85 | SF10 | 2.123 |  |
| 14 | 7.614 | 0.05 | air | 1.999 |  |
| 15 | 1.436 | 1.661 | LAK10 | 1.434 |  |
| 16 | 1.664 | 0.45 | 1.333044031 / 55.79432151 | 0.7355 | to the image |
| 17 | -1.994 |  |  | 0.1606 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 1.064 um |
|---|---|
| 1.48 / 100 | 1.473542 |
| BK7 | 1.5066348 |
| SF10 | 1.7021716 |
| LAK10 | 1.7031108 |
| 1.333044031 / 55.79432151 | 1.3262178 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_mag | paraxial magnification, magnitude |  | 0.2965333 |  | 0.000593 | zemax | Liang2002a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 0.16056605 | mm | 0.00161 | zemax | Liang2002a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Liang2002a.zmx` and
  `prescription_files/Liang2002a.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and corrected: number of elements
  (8, the water in front of the image had been counted as a lens); a row that stood twice in the table
  of indices; the ray aiming of the Zemax file, which was missing.
