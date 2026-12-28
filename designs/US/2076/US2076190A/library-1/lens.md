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
- wavelength_um: 0.5875618, 0.55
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
- Wavelengths: 0.5875618 um for the values of the patent, which gives the indices for the D line only. 0.55 um
  for the values of the Zemax file.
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
| f | focal length | 0.5875618 um | 100 | mm | 0.51 | printed | text |
| f_1_3 | focal length of the front component, surfaces 1-3 in air | 0.5875618 um | 177.8 | mm | 1.42 | printed | text |
| f_4_6 | focal length of the second component, surfaces 4-6 in air | 0.5875618 um | 88.9 | mm | 0.711 | printed | text |
| f_7_8 | focal length of the rear element, surfaces 7-8 in air | 0.5875618 um | -65.7 | mm | 0.526 | printed | text |
| bf | paraxial back focus, surface 8 to the image, object at infinity | 0.5875618 um | 5.315 | mm | 0.0213 | printed | text |
| zemax_f | focal length, magnitude, in the image medium | 0.55 um | 101.3721 | mm | 0.101 | zemax | 2076190.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity | 0.55 um | 5.483243 | mm | 0.0203 | zemax | 2076190.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields | 0.55 um | 16.289365 | mm | 0.163 | zemax | 2076190.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/2076190.zmx` and
  `prescription_files/2076190.txt`. They were converted by a script.
- Radii, thicknesses and glasses agree with the table of the patent. The table leaves out the sign of the
  second radius (68.3); the drawing sheet has -68.3. The distance to the image is the paraxial one of the
  Zemax file.
- The back focus is printed as 2.70 mm for the lens scaled by 0.508 to a focal length of 50.80 mm, which is
  5.315 mm here.
- A second AI compared the numbers with the source and corrected: focal lengths of the three components and
  back focus added; wavelength of the printed values is the line of the printed indices.
