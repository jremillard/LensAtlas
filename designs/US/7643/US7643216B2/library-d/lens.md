# Stereo microscope objective, 7 elements, 65.59 mm, f/1.23

- lens: US7643216B2/library-d
- source: US7643216B2
- example: LensLibrary design 7643216d
- type: stereo microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 65.59
- f_number: 1.23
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
- F-number 1.23 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 6, 10.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 10 | air | 30.1 |  |
| 2 | 125.885 | 12.2 | 1.498 / 81.1 | 27.79 |  |
| 3 | -68.294 | 4.5 | 1.716 / 53.6 | 27.12 |  |
| 4 | -237.162 | 8.2 | air | 26.19 |  |
| 5 | -48.347 | 14.4 | 1.489 / 70.2 | 25.55 | stop |
| 6 | -89.771 | 1.77 | air | 29.68 |  |
| 7 | 254.821 | 17.9 | 1.44 / 94.6 | 31.43 |  |
| 8 | -71.814 | 0.2 | air | 32.24 |  |
| 9 | 415.764 | 4.5 | 1.716 / 53.6 | 31.5 |  |
| 10 | 46.308 | 20.5 | 1.44 / 94.6 | 30.34 |  |
| 11 | -135.296 | 0.21 | air | 30.75 |  |
| 12 | 46.98 | 15 | 1.498 / 81.1 | 30.82 |  |
| 13 | 378.759 | 49.65037347 | air | 29.58 | to the image |
| 14 | infinity |  |  | 11.63 | image |

Materials with two numbers are index / Abbe number. The patent prints them for the e line (546.1 nm).
The Zemax file takes them for the d line (587.6 nm), and so do the values below.

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.498 / 81.1 | 1.5022011 | 1.4980012 | 1.4960629 |
| 1.716 / 53.6 | 1.7253208 | 1.7160026 | 1.711968 |
| 1.489 / 70.2 | 1.4938033 | 1.4890014 | 1.4868402 |
| 1.44 / 94.6 | 1.4431511 | 1.440001 | 1.4385017 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.59 | mm | 0.262 | printed | text |
| wd | working distance |  | 49.6 | mm | 0.198 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 67.24689 | mm | 0.0672 | zemax | 7643216d.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 49.65037 | mm | 0.0497 | zemax | 7643216d.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 11.633815 | mm | 0.116 | zemax | 7643216d.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7643216d.zmx` and
  `prescription_files/7643216d.txt`. They were converted by a script.
- The printed focal length of 65.59 does not follow from the table of the patent, which gives 67.25.
- A second AI compared the numbers with the source and corrected: meaning of the index and Abbe
  number (e line in the patent).
- **Doubtful value** `f` (calculated 67.247): the reason is given in the notes above.
