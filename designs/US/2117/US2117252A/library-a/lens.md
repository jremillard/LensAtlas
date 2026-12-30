# Camera lens, 6 elements, 100 mm, f/6

- lens: US2117252A/library-a
- source: US2117252A
- example: LensLibrary design 2117252a
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 25
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A double Gauss lens by Horace Lee, from the patent "Lens for photography and the like".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 6.
- F-number 6 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 18, 25.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 64.4 | 8 | 1.61 / 53.3 | 29.36 |  |
| 2 | 265 | 0.5 | air | 28.19 |  |
| 3 | 40.4 | 14.6 | 1.6234 / 56.2 | 23.1 |  |
| 4 | 226.7 | 4 | 1.6083 / 39.6 | 16.97 |  |
| 5 | 24.7 | 10 | air | 11.96 |  |
| 6 | infinity | 10 | air | 5.449 | stop |
| 7 | -28.9 | 4 | 1.6054 / 38 | 11.66 |  |
| 8 | 46.4 | 13 | 1.6209 / 57.2 | 18.44 |  |
| 9 | -37.4 | 0.5 | air | 20.44 |  |
| 10 | 178.9 | 8.1 | 1.6234 / 56.2 | 25.83 |  |
| 11 | -104 | 65.77345145 | air | 26.59 | to the image |
| 12 | infinity |  |  | 46.3 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.61 / 53.3 | 1.6179873 | 1.6100023 | 1.6065473 |
| 1.6234 / 56.2 | 1.6311257 | 1.6234022 | 1.6200376 |
| 1.6083 / 39.6 | 1.6191248 | 1.608303 | 1.6037699 |
| 1.6054 / 38 | 1.6166394 | 1.6054031 | 1.6007143 |
| 1.6209 / 57.2 | 1.6284548 | 1.6209022 | 1.6176043 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | text |
| zemax_f | focal length, magnitude, in the image medium |  | 100.5902 | mm | 0.101 | zemax | 2117252a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 65.77345 | mm | 0.0658 | zemax | 2117252a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 46.296695 | mm | 0.463 | zemax | 2117252a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/2117252a.zmx` and
  `prescription_files/2117252a.txt`. They were converted by a script.
- The patent has F/2; here it is F/6.
- This is example I of the patent, whose table is for a focal length of 1. The stop in the middle of the air space
  is from the library.
- A second AI compared the numbers with the source and found no mistake.
- **Doubtful value** `f` (calculated 100.59): the table is printed for a focal length of 1 with few
  digits, and the difference is 0.6 %.
