# Endoscope objective, 6 elements, 0.96 mm, f/1.37

- lens: US7821720B2/library-b
- source: US7821720B2
- example: LensLibrary design 7821720b
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.96
- f_number: 1.37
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
- Stop: surface 4.
- Entrance pupil diameter 0.7.
- Fields, field angle in deg, in y: 0, 25, 50, 85.
- Vignetting factors as in Zemax (a ray at Py of the pupil goes through VDY + Py (1 - VCY), one at Px
  through Px (1 - VCX)), used only for `zemax_ih`: at 25 deg VDY -0.00737256, VCX 2.86131e-06, VCY 0.00737264; at 50 deg VDY -0.207492, VCX 0.0162437, VCY 0.207513; at 85 deg VDY -0.402433, VCX 0.0754136, VCY 0.402473.
- Wavelengths: 0.5875618 um for the values of the patent, 0.55 um for those of the Zemax file. The patent
  names no wavelength for its focal lengths; 0.5875618 um is the line for which its glass codes give the index.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 12.55 | 0.25 | air | 2.803 |  |
| 2 | 12.3 | 0.323 | 1.530894 / 66.18 | 1.893 |  |
| 3 | 0.8228 | 1.396 | air | 0.8218 |  |
| 4 | infinity | 0.3 | air | 0.6801 | stop |
| 5 | -3.61427 | 0.734 | 1.62041 / 60.32 | 0.7731 |  |
| 6 | -1.68472 | 0.1 | air | 0.9643 |  |
| 7 | 16.54421 | 0.733 | 1.542767 / 65.22 | 1.048 |  |
| 8 | -3.37801 | 0.1 | air | 1.1 |  |
| 9 | 2.74422 | 1.403 | 1.729373 / 46.04 | 1.1 |  |
| 10 | -1.35 | 0.45 | 1.755201 / 27.58 | 1.1 |  |
| 11 | -42.46217 | 0.098 | air | 1.1 |  |
| 12 | infinity | 1.5 | 1.4585 / 67.8 | 1.1 |  |
| 13 | infinity | 0.138 | air | 1.1 | to the image |
| 14 | infinity |  |  | 1.018 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| surface | Zemax file | index at 0.55 um |
|---|---|---|
| 2 | 1.53 / 89.4 | 1.5312803 |
| 5 | 1.62 / 41 | 1.6232119 |
| 7 | 1.542 / 76.7 | 1.5435195 |
| 9 | 1.729 / 37.3 | 1.7331458 |
| 10 | 1.755 / 20.1 | 1.7629203 |
| 12 | 1.458 / 50 | 1.4599516 |

The Zemax file has other glasses than the patent (see the notes). This table has its index and Abbe number
and the refractive index at 0.55 um from the Zemax report. Use these indices for the values with `zemax_`,
and only for them.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.0051 | printed | text |
| f_2_3 | focal length of surfaces 2-3 in air |  | -1.685 | mm | 0.0135 | printed | text |
| f_5_13 | focal length of surfaces 5-13 in air |  | 1.60 | mm | 0.0128 | printed | text |
| zemax_f | focal length, magnitude, in the image medium | 0.55 um, indices of the Zemax file | 0.9539849 | mm | 0.000954 | zemax | 7821720b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity | 0.55 um, indices of the Zemax file | 0.07092363 | mm | 0.000191 | zemax | 7821720b.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields | 0.55 um, indices of the Zemax file | 1.018353 | mm | 0.0102 | zemax | 7821720b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7821720b.zmx` and
  `prescription_files/7821720b.txt`. They were converted by a script.
- **Corrected** after the patent: the glasses. The patent prints codes such as 530894.6618, which mean index
  1.530894 and Abbe number 66.18. The Zemax file has 1.53 / 89.4 for it, because it reads the digits in
  another way.
- Radii and thicknesses agree with the table of the patent. Surface 1 is a dummy surface of the Zemax file.
  The patent has a flat one, 15 mm in front of the lens. It has no effect.
- A second AI compared the numbers with the source and corrected: indices and Abbe numbers of all glasses;
  wavelength of the printed values; tolerance of the second group (1.60 is printed with three digits).
