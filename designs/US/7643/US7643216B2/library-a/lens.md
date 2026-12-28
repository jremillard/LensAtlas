# Stereo microscope objective, 8 elements, 50 mm, f/0.9

- lens: US7643216B2/library-a
- source: US7643216B2
- example: LensLibrary design 7643216a
- type: stereo microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 0.9
- half_field_deg: 8
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

The common objective of a stereo microscope, with the object in its focal plane, from the patent
"Microscope objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 5.
- F-number 0.9 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 5, 8.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 10 | air | 30.11 |  |
| 2 | 258.513 | 8.8 | 1.49845 / 81.3 | 28.48 |  |
| 3 | -79.7217 | 6 | 1.60718 / 37.76 | 28.21 |  |
| 4 | -193.866 | 7.59559 | air | 27.33 |  |
| 5 | -48.6973 | 9.4 | 1.58482 / 40.56 | 27.5 | stop |
| 6 | -172.7772 | 6.71704 | air | 30.86 |  |
| 7 | -334.943 | 22.7 | 1.49845 / 81.3 | 33.29 |  |
| 8 | -65.5505 | 0.2 | air | 36.44 |  |
| 9 | 86.5932 | 21.2 | 1.49845 / 81.3 | 37.18 |  |
| 10 | -86.5932 | 9 | 1.74794 / 44.6 | 36.56 |  |
| 11 | -487.025 | 0.2 | air | 35.93 |  |
| 12 | 61.77 | 10 | 1.49845 / 81.3 | 34.39 |  |
| 13 | 156.2255 | 0.2 | air | 33.45 |  |
| 14 | 45.6448 | 12.7 | 1.49845 / 81.3 | 30.62 |  |
| 15 | 143.2834 | 34.01168179 | air | 28.7 | to the image |
| 16 | infinity |  |  | 7.19 | image |

Materials with two numbers are index / Abbe number. The patent prints them for the e line (546.1 nm).
The Zemax file takes them for the d line (587.6 nm), and so do the values below.

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.49845 / 81.3 | 1.502644 | 1.4984512 | 1.4965154 |
| 1.60718 / 37.76 | 1.618526 | 1.6071831 | 1.6024526 |
| 1.58482 / 40.56 | 1.5949738 | 1.5848228 | 1.580561 |
| 1.74794 / 44.6 | 1.7597161 | 1.7479433 | 1.7429529 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.5 | printed | text |
| wd | working distance, from surface 15 to the paraxial image |  | 33.23399 | mm | 0.133 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 50.68487 | mm | 0.0507 | zemax | 7643216a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 34.01168 | mm | 0.034 | zemax | 7643216a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 7.18967 | mm | 0.0719 | zemax | 7643216a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7643216a.zmx` and
  `prescription_files/7643216a.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- **Doubtful in the source:** the table gives a focal length of 50.68 and a working distance of
  34.01, not 50 and 33.234.
- A second AI compared the numbers with the source and corrected: meaning of the index and Abbe
  number (e line in the patent).
