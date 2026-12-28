# Stereo microscope objective, 6 elements, 100 mm, f/1.8

- lens: US7643216B2/library-b
- source: US7643216B2
- example: LensLibrary design 7643216b
- type: stereo microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 12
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
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 6, 12.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 10 | air | 33.21 |  |
| 2 | -613.122 | 14 | 1.62247 / 63.19 | 31.25 |  |
| 3 | -41.8692 | 7.8 | 1.51872 / 63.96 | 31.16 |  |
| 4 | -152.2544 | 11.20295 | air | 28.12 |  |
| 5 | -45.6448 | 8.7 | 1.61664 / 44.27 | 26.41 | stop |
| 6 | -120.5853 | 1.91858 | air | 30.39 |  |
| 7 | 128.6295 | 14.7 | 1.49845 / 81.05 | 33.78 |  |
| 8 | -101.082 | 0.15 | air | 34.24 |  |
| 9 | 133.3541 | 9.7 | 1.75844 / 52.09 | 34.08 |  |
| 10 | 45.975 | 27 | 1.49845 / 81.05 | 31.88 |  |
| 11 | -109.0283 | 81.10256702 | air | 32.05 | to the image |
| 12 | infinity |  |  | 23.7 | image |

Materials with two numbers are index / Abbe number. The patent prints them for the e line (546.1 nm).
The Zemax file takes them for the d line (587.6 nm), and so do the values below.

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.62247 / 63.19 | 1.6292968 | 1.622472 | 1.6194499 |
| 1.51872 / 63.96 | 1.5243373 | 1.5187216 | 1.5162305 |
| 1.61664 / 44.27 | 1.6264235 | 1.6166427 | 1.6125 |
| 1.49845 / 81.05 | 1.5026577 | 1.4984512 | 1.4965102 |
| 1.75844 / 52.09 | 1.7686104 | 1.7584429 | 1.7540561 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| wd | working distance |  | 81.08262 | mm | 0.324 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 100.4729 | mm | 0.1 | zemax | 7643216b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 81.10257 | mm | 0.0811 | zemax | 7643216b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 23.703015 | mm | 0.237 | zemax | 7643216b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7643216b.zmx` and
  `prescription_files/7643216b.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
- At 12 deg no ray reaches the lower edge of the stop: the paraxial stop radius is 26.41, and the
  lowest point that a ray can reach is about -24.8. The upper edge ray lands at 21.0, so the 23.70
  of `zemax_ih` belongs to no edge ray. Expect it to fail.
- A second AI compared the numbers with the source and corrected: meaning of the index and Abbe
  number (e line in the patent).
