# Projection lens, 5 elements, 100 mm, f/1.6

- lens: US2076190A/library-1
- source: US2076190A
- example: LensLibrary design 2076190
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.6
- half_field_deg: 8
- wavelength_um: 0.55
- reading: LensLibrary

## Description

A fast lens for cinema projection with a small field, from the patent "Projection objective".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 5, 8.
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 9, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 71.4 | 21.9 | 1.52628 / 59.6 | 31.68 | stop |
| 2 | -68.3 | 3.52 | 1.61644 / 36.6 | 31.11 |  |
| 3 | 936 | 77.3 | air | 30.57 |  |
| 4 | 34.75 | 17.54 | 1.51385 / 64 | 25.65 |  |
| 5 | -53.4 | 3.52 | 1.61644 / 36.6 | 25.81 |  |
| 6 | 235.5 | 19.6 | air | 22.58 |  |
| 7 | -34.75 | 1.985 | 1.61644 / 36.6 | 16.6 |  |
| 8 | -246.8 | 5.483242792 | air | 16.58 | to the image |
| 9 | infinity |  |  | 16.29 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.55 um |
|---|---|
| 1.52628 / 59.6 | 1.5281676 |
| 1.61644 / 36.6 | 1.6200119 |
| 1.51385 / 64 | 1.5155689 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 101.3721 | mm | 0.101 | zemax | 2076190.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 5.483243 | mm | 0.0203 | zemax | 2076190.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 16.289365 | mm | 0.163 | zemax | 2076190.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/2076190.zmx` and
  `prescription_files/2076190.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
