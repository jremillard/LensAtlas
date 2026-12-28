# Fisheye lens, 8 elements, 15.99 mm, f/2.84 (Yang2016a)

- lens: LensLibrary/Yang2016a
- source: LensLibrary
- example: LensLibrary design Yang2016a
- type: fisheye lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.99
- f_number: 2.84
- half_field_deg: 90
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A fisheye lens for 35 mm cameras with a field of 180 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 11.
- F-number 2.84 (focal length divided by entrance pupil diameter).
- Fields, field angle in deg, in y: 0, 30, 60, 90.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 17, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 81 | 5 | air | 45.02 |  |
| 2 | 76.461 | 3 | 1.6968 / 55.4 | 35.42 |  |
| 3 | 20.615 | 16.324 | air | 19.84 |  |
| 4 | -144.269 | 2.5 | 1.6968 / 55.4 | 19.93 |  |
| 5 | 19.579 | 10.993 | air | 15.46 |  |
| 6 | 168.743 | 4 | 1.51112 / 60.4 | 16.05 |  |
| 7 | -118.106 | 0 | air | 16.17 |  |
| 8 | 26.797 | 4 | 1.5168 / 64.2 | 16.38 |  |
| 9 | 35.702 | 5 | 1.64769 / 33.8 | 15.89 |  |
| 10 | -198.347 | 15.645 | air | 15.73 |  |
| 11 | infinity | 3.575 | air | 7.241 | stop |
| 12 | 83.789 | 4.715 | 1.497 / 81.6 | 9.82 |  |
| 13 | -13.597 | 1.5 | 1.80518 / 25.4 | 9.807 |  |
| 14 | -30.051 | 0 | air | 11.28 |  |
| 15 | 123.727 | 4 | 1.5168 / 64.2 | 12.52 |  |
| 16 | -52.823 | 38.25244528 | air | 12.94 | to the image |
| 17 | infinity |  |  | 21.96 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.6968 / 55.4 | 1.705565 | 1.6968025 | 1.6929924 |
| 1.51112 / 60.4 | 1.5169962 | 1.5111217 | 1.5085373 |
| 1.5168 / 64.2 | 1.5223747 | 1.5168016 | 1.514328 |
| 1.64769 / 33.8 | 1.6612485 | 1.6476937 | 1.6420939 |
| 1.497 / 81.6 | 1.5011655 | 1.4970012 | 1.4950772 |
| 1.80518 / 25.4 | 1.8277413 | 1.8051861 | 1.7960544 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.99 | mm | 0.064 | printed | Yan, master's thesis, University of Arizona 2016, tables 6.4 and 6.6 |
| bf | back focus, from the last surface with power |  | 38.09 | mm | 0.152 | printed | Yan, master's thesis, University of Arizona 2016, tables 6.4 and 6.6 |
| ih | image height of the chief ray, magnitude | 90 deg | 20.8 | mm | 0.416 | printed | Yan, master's thesis, University of Arizona 2016, tables 6.4 and 6.6 |
| lateral | largest difference between the image heights of the chief rays of the three wavelengths | 0, 30, 60 and 90 deg | 10.3 | um | 0.3 | printed | Yan, master's thesis, University of Arizona 2016, tables 6.4 and 6.6 |
| zemax_f | focal length, magnitude, in the image medium |  | 15.9877 | mm | 0.016 | zemax | Yang2016a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity |  | 38.25245 | mm | 0.0383 | zemax | Yang2016a.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 21.96205 | mm | 0.22 | zemax | Yang2016a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Yang2016a.zmx` and
  `prescription_files/Yang2016a.txt`. They were converted by a script.
- The thesis was not available to the second reader, so the four printed values were not compared
  with it. The definition of `lateral` is an assumption.
- The table gives a chief ray height of 21.88 at 90 deg and a paraxial back focus of 38.25. The
  printed 20.8 and 38.09 do not follow from it. Expect `ih` and `bf` to fail.
- `lateral` depends strongly on the dispersion curves: the Zemax indices above give 9.90 um.
- A second AI compared the numbers with the source and corrected: exact definition of `lateral`. The
  numbers of the Zemax file agree.
