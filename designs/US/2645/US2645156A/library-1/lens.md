# Camera lens, 5 elements, 100 mm, f/3.5

- lens: US2645156A/library-1
- source: US2645156A
- example: LensLibrary design 2645156
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 26.6
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A five-lens objective by Albrecht Tronnier, of the Heliar and Ultron period, from the patent
"Five-lens photographic objective comprising three members separated by air spaces".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 6.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 17.7, 26.6.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 30.81 | 7.702 | 1.6511 / 58.6 | 17 |  |
| 2 | -89.35 | 1.849 | 1.60266 / 38.4 | 17 |  |
| 3 | 580.38 | 3.521 | air | 14.86 |  |
| 4 | -80.63 | 1.849 | 1.64282 / 47.9 | 12.8 |  |
| 5 | 28.34 | 4.625 | air | 11.51 |  |
| 6 | infinity | 2.554 | air | 11.66 | stop |
| 7 | infinity | 1.849 | 1.58241 / 40.6 | 13.02 |  |
| 8 | 32.19 | 7.271 | 1.69347 / 53.5 | 16 |  |
| 9 | -52.99 | 82.04567992 | air | 16 | to the image |
| 10 | infinity |  |  | 49.42 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 100.019 | mm | 0.1 | zemax | 2645156.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 82.04568 | mm | 0.082 | zemax | 2645156.txt |
| zemax_ih | largest distance of any ray from the center of the image surface, all fields and wavelengths, full aperture |  | 49.41731 | mm | 0.494 | zemax | 2645156.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/2645156.zmx` and
  `prescription_files/2645156.txt`. They were converted by a script.
- Radii, thicknesses, glasses and aspheric terms were compared with the tables of the patent and
  agree, apart from rounding, scale and focus.
