# Stereo microscope objective, 8 elements, 80 mm, f/1.45

- lens: US7643216B2/library-c
- source: US7643216B2
- example: LensLibrary design 7643216c
- type: stereo microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80
- f_number: 1.45
- half_field_deg: 10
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
- F-number 1.45 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 5, 10.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 10 | air | 31.39 |  |
| 2 | -276.92831 | 7.65175 | 1.62286 / 60.08 | 29.91 |  |
| 3 | -65.99372 | 7 | 1.51045 / 60.98 | 29.77 |  |
| 4 | -214.01477 | 10.76007 | air | 28.44 |  |
| 5 | -49.2205 | 7 | 1.75844 / 52.1 | 27.39 | stop |
| 6 | -82.85538 | 0.15 | air | 30.64 |  |
| 7 | 121.89972 | 17.4 | 1.53019 / 67.58 | 33.93 |  |
| 8 | -78.2061 | 0.15 | air | 34.31 |  |
| 9 | 160.14134 | 18.7 | 1.48794 / 80.07 | 32.72 |  |
| 10 | -56.32682 | 7 | 1.75844 / 52.1 | 31.85 |  |
| 11 | 76.6279 | 2.04381 | air | 31.35 |  |
| 12 | 81.26925 | 13.5 | 1.53019 / 67.58 | 32 |  |
| 13 | -179.1018 | 0.15 | air | 32.2 |  |
| 14 | 87.89693 | 11.1 | 1.53019 / 67.58 | 32.02 |  |
| 15 | -330.28404 | 61.02749212 | air | 31.5 | to the image |
| 16 | infinity |  |  | 14.2 | image |

Materials with two numbers are index / Abbe number. The patent prints them for the e line (546.1 nm).
The Zemax file takes them for the d line (587.6 nm), and so do the values below.

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.62286 / 60.08 | 1.6300606 | 1.6228621 | 1.6196975 |
| 1.51045 / 60.98 | 1.5162602 | 1.5104517 | 1.5078928 |
| 1.75844 / 52.1 | 1.7686084 | 1.7584429 | 1.7540569 |
| 1.53019 / 67.58 | 1.5356099 | 1.5301916 | 1.5277677 |
| 1.48794 / 80.07 | 1.4921123 | 1.4879412 | 1.4860208 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80 | mm | 0.51 | printed | text |
| wd | working distance |  | 61 | mm | 0.244 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 79.9999 | mm | 0.08 | zemax | 7643216c.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 61.02749 | mm | 0.061 | zemax | 7643216c.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 14.199395 | mm | 0.142 | zemax | 7643216c.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7643216c.zmx` and
  `prescription_files/7643216c.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- A second AI compared the numbers with the source and corrected: meaning of the index and Abbe
  number (e line in the patent); tolerance of `wd` (the patent prints 61.00000).
