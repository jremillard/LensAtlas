# Fisheye lens, 10 elements, 7.9995 mm, f/4 (Miyamoto1964)

- lens: LensLibrary/Miyamoto1964
- source: LensLibrary
- example: LensLibrary design Miyamoto1964
- type: fisheye lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.9995
- f_number: 4
- half_field_deg: 90
- wavelength_um: 0.5875618
- reading: LensLibrary

## Description

A fisheye lens after K. Miyamoto, 1964, with a field of 180 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter 2.
- Fields, field angle in deg, in y: 0, 60, 90.
- Wavelengths: 0.5875618 um. The main one is 0.5875618 um.
- Rays are aimed at the stop. Its radius for every field is 2.5388, the height of the real edge ray of
  the axial beam at surface 10 (the paraxial one is 2.5310).
- Image: surface 18, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 47.91 | 2.8 | 1.5168 / 64.2 | 34.87 |  |
| 2 | 18.85 | 15.2 | air | 18.76 |  |
| 3 | 48.4 | 2.4 | 1.4883 / 70.4 | 16.32 |  |
| 4 | 8.88 | 9.6 | air | 8.665 |  |
| 5 | -36.16 | 0.8 | 1.4883 / 70.4 | 7.41 |  |
| 6 | 10.21 | 3.6 | 1.7865 / 26 | 6.287 |  |
| 7 | 37 | 2 | air | 5.595 |  |
| 8 | infinity | 1.2 | 1.5174 / 59 | 4.687 |  |
| 9 | infinity | 3 | air | 4.269 |  |
| 10 | infinity | 1 | air | 2.539 | stop |
| 11 | 3078 | 0.8 | 1.7865 / 26 | 3.364 |  |
| 12 | 7.6 | 8.8 | 1.7445 / 45 | 4.131 |  |
| 13 | -13 | 10.4 | air | 6.562 |  |
| 14 | 110 | 1.6 | 1.7865 / 26 | 10.44 |  |
| 15 | 14.17 | 12 | 1.7023 / 41 | 11.24 |  |
| 16 | -32 | 1.5 | 1.6686 / 41.9 | 12.12 |  |
| 17 | -26.98 | 12.07646356 | air | 12.31 | to the image |
| 18 | infinity |  |  | 12.6 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.5875618 um |
|---|---|
| 1.5168 / 64.2 | 1.5168016 |
| 1.4883 / 70.4 | 1.4883014 |
| 1.7865 / 26 | 1.7865058 |
| 1.5174 / 59 | 1.5174017 |
| 1.7445 / 45 | 1.7445032 |
| 1.7023 / 41 | 1.7023034 |
| 1.6686 / 41.9 | 1.6686031 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 7.999497 | mm | 0.008 | zemax | Miyamoto1964.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 12.07646 | mm | 0.0121 | zemax | Miyamoto1964.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 12.59873 | mm | 0.126 | zemax | Miyamoto1964.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Miyamoto1964.zmx` and
  `prescription_files/Miyamoto1964.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and corrected: size of the stop that the rays fill.
