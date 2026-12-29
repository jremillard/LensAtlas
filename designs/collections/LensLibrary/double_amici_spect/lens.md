# Spectrometer, 6 elements, 159.898 mm, f/7.99 (double_amici_spect)

- lens: LensLibrary/double_amici_spect
- source: LensLibrary
- example: LensLibrary design double_amici_spect
- type: spectrometer
- elements: 6
- surfaces: sphere, tilted plane
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 159.898
- f_number: 7.99
- half_field_deg: 8.208
- wavelength_um: 0.4, 0.5, 0.7
- reading: LensLibrary

## Description

A direct-vision spectrometer with a double Amici prism.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- The prism faces are tilted planes: z = the coefficient of x^0 y^1 times y.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter 20.
- Fields, field angle in deg as (x, y): (0, 0), (-7.64, 3), (7.64, -3), (0, -7.64), (0, 7.64).
- Wavelengths: 0.4, 0.5, 0.7 um. The main one is 0.5 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 16 | air | 24.09 |  |
| 2 | XY polynomial | infinity | 18.48 | BK7 | 16 | z = 0.3153 y |
| 3 | XY polynomial | infinity | 9.24 | N-SF57 | 16 | z = -0.4557 y |
| 4 | sphere | infinity | 9.24 | N-SF57 | 16 |  |
| 5 | XY polynomial | infinity | 18.48 | BK7 | 16 | z = 0.4557 y |
| 6 | XY polynomial | infinity | 47.62030473 | air | 16 | z = -0.3153 y |
| 7 | sphere | 604.72 | 8.24 | SF10 | 20 | stop |
| 8 | sphere | 69.04 | 12.88 | BAFN10 | 20 |  |
| 9 | sphere | -112.88 | 155.3984816 | air | 20 | 45408 |
| 10 | sphere | infinity |  |  | 26.88 | image |

| term | surface 2 | surface 3 | surface 5 | surface 6 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^1 | 0.3153 | -0.4557 | 0.4557 | -0.3153 |

| material | 0.4 um | 0.5 um | 0.7 um |
|---|---|---|---|
| BK7 | 1.5308485 | 1.5214145 | 1.513064 |
| N-SF57 | 1.9180523 | 1.8674638 | 1.8316379 |
| SF10 | 1.7782561 | 1.7431912 | 1.7172862 |
| BAFN10 | 1.6960504 | 1.6782523 | 1.6636895 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zemax_f | focal length, magnitude, in the image medium |  | 159.8975 | mm | 0.16 | zemax | double_amici_spect.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 158.608 | mm | 0.159 | zemax | double_amici_spect.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 26.8808 | mm | 0.269 | zemax | double_amici_spect.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/double_amici_spect.zmx` and
  `prescription_files/double_amici_spect.txt`. They were converted by a script.
- No published numbers for this design were found, so all expected values are from a Zemax report.
  They only show that a package agrees with Zemax.
- A second AI compared the numbers with the source and found no mistake.
