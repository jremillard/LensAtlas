# Endoscope objective, 7 elements, 0.96 mm, f/1.92

- lens: US7821720B2/library-a
- source: US7821720B2
- example: LensLibrary design 7821720a
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.96
- f_number: 1.92
- half_field_deg: 85
- wavelength_um: 0.5875618, 0.55
- reading: LensLibrary

## Description

A very wide endoscope objective with a large aperture, from the patent "Endoscope objective lens
with large entrance pupil diameter and high numerical aperture".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 0.5.
- Fields, field angle in deg, in y: 0, 25, 50, 85.
- Wavelengths: 0.5875618 um for the values of the patent, 0.55 um for those of the Zemax file. The patent
  names no wavelength for its focal lengths; 0.5875618 um is the line for which its glass codes give the index.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 15, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 24 | 0.25 | air | 3.056 |  |
| 2 | 23.24 | 0.42 | 1.562712 / 63.76 | 1.711 |  |
| 3 | 0.80385 | 0.703 | air | 0.7837 |  |
| 4 | infinity | 1.44 | 1.755201 / 27.58 | 0.7601 |  |
| 5 | infinity | 0.1 | air | 0.5211 | stop |
| 6 | -4.83861 | 0.807 | 1.62041 / 60.32 | 0.5804 |  |
| 7 | -1.81488 | 0.1 | air | 0.8988 |  |
| 8 | 4.91982 | 1.098 | 1.559702 / 63.97 | 1.135 |  |
| 9 | -3.63847 | 0.098 | air | 1.277 |  |
| 10 | 2.6188 | 1.2 | 1.62041 / 60.32 | 1.345 |  |
| 11 | -1.94907 | 0.433 | 1.755201 / 27.58 | 1.288 |  |
| 12 | infinity | 0.1 | air | 1.22 |  |
| 13 | infinity | 1.5 | 1.4585 / 67.8 | 1.208 |  |
| 14 | infinity | 0.087 | air | 1.075 | to the image |
| 15 | infinity |  |  | 1.064 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| surface | Zemax file | index at 0.55 um |
|---|---|---|
| 2 | 1.562 / 71.2 | 1.5636941 |
| 4 | 1.755 / 20.1 | 1.7629203 |
| 6 | 1.62 / 41 | 1.6232119 |
| 8 | 1.559 / 70.2 | 1.5607084 |
| 10 | 1.62 / 41 | 1.6232119 |
| 11 | 1.755 / 20.1 | 1.7629203 |
| 13 | 1.458 / 50 | 1.4599516 |

The Zemax file has other glasses than the patent (see the notes). This table has its index and Abbe number
and the refractive index at 0.55 um from the Zemax report. Use these indices for the values with `zemax_`,
and only for them.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.0051 | printed | text |
| f_2_5 | focal length of surfaces 2-5 in air |  | -1.485 | mm | 0.0119 | printed | text |
| f_6_14 | focal length of surfaces 6-14 in air |  | 1.776 | mm | 0.0142 | printed | text |
| zemax_f | focal length, magnitude, in the image medium | 0.55 um, indices of the Zemax file | 0.9559985 | mm | 0.000956 | zemax | 7821720a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity | 0.55 um, indices of the Zemax file | 0.04851534 | mm | 0.000191 | zemax | 7821720a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields | 0.55 um, indices of the Zemax file | 1.0637405 | mm | 0.0106 | zemax | 7821720a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7821720a.zmx` and
  `prescription_files/7821720a.txt`. They were converted by a script.
- **Corrected** after the patent: the glasses. The patent prints codes such as 562712.6376, which mean index
  1.562712 and Abbe number 63.76. The Zemax file has 1.562 / 71.2 for it, because it reads the digits in
  another way.
- Radii and thicknesses agree with the table of the patent. Surface 1 is a dummy surface of the Zemax file.
  The patent has a flat one, 15 mm in front of the lens. It has no effect.
- A second AI compared the numbers with the source and corrected: indices and Abbe numbers of all glasses;
  wavelength of the printed values.
