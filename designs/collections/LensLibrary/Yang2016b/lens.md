# Fisheye zoom lens, 10 elements, 9.1 to 16.2 mm, f/3.2 to 4.1 (Yang2016b)

- lens: LensLibrary/Yang2016b
- source: LensLibrary
- example: LensLibrary design Yang2016b
- type: fisheye zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.1 to 16.2
- f_number: 3.2 to 4.1
- half_field_deg: 90
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: LensLibrary

## Description

A fisheye zoom lens for photography with a field of 180 degrees at every zoom position.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 10.
- Aperture: see the table.
- Fields, field angle in deg, in y: 0, 30, 60, 90.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop, so its paraxial size is filled for every field.
- Image: surface 18, plane.

| position | F-number | half field (deg) | d7 | d17 |
|---|---|---|---|---|
| 1 | 3.2 | 90 | 26.604 | 38 |
| 2 | 3.6 | 90 | 12.58 | 45.602 |
| 3 | 4.1 | 90 | 4.072 | 53.762 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | 108.248 | 2.238 | 1.6779 / 55.2 | 34.53 |  |
| 2 | even asphere | 15.908 | 22.694 | air | 17.84 | asphere |
| 3 | sphere | -41.131 | 2 | 1.618 / 63.4 | 15.46 |  |
| 4 | sphere | 23.403 | 5.818 | 1.78472 / 25.7 | 14.04 |  |
| 5 | sphere | 137.397 | 5.921 | air | 13.69 |  |
| 6 | sphere | -20.462 | 2.685 | 1.5168 / 64.2 | 13.69 |  |
| 7 | sphere | -25.48 | d7 | air | 14.21 |  |
| 8 | sphere | 29.267 | 2 | 1.50847 / 61.2 | 10.16 |  |
| 9 | sphere | 631.432 | 12.375 | air | 10.11 |  |
| 10 | sphere | infinity | 0.179 | air | 6.302 | stop |
| 11 | sphere | 25.937 | 5.232 | 1.49782 / 67 | 6.606 |  |
| 12 | sphere | -16.698 | 1 | 1.883 / 40.8 | 6.884 |  |
| 13 | sphere | 25.856 | 7.861 | 1.60342 / 38 | 7.48 |  |
| 14 | sphere | -28.408 | 0 | air | 8.856 |  |
| 15 | sphere | 149.053 | 1.305 | 1.80518 / 25.4 | 9.224 |  |
| 16 | sphere | 37.205 | 3.805 | 1.618 / 63.4 | 9.426 |  |
| 17 | sphere | -39.784 | d17 | air | 9.611 | to the image |
| 18 | sphere | infinity |  |  | 11.99 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| 1.6779 / 55.2 | 1.6864594 | 1.6779024 | 1.6741835 |
| 1.618 / 63.4 | 1.6247543 | 1.6180019 | 1.6150105 |
| 1.78472 / 25.7 | 1.8064468 | 1.7847259 | 1.7759256 |
| 1.5168 / 64.2 | 1.5223747 | 1.5168016 | 1.514328 |
| 1.50847 / 61.2 | 1.514236 | 1.5084717 | 1.505931 |
| 1.49782 / 67 | 1.5029552 | 1.4978215 | 1.495528 |
| 1.883 / 40.8 | 1.8982381 | 1.8830042 | 1.8766048 |
| 1.60342 / 38 | 1.6146226 | 1.6034231 | 1.5987497 |
| 1.80518 / 25.4 | 1.8277413 | 1.8051861 | 1.7960544 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary.

The rows with index / Abbe number show how Zemax made a dispersion curve of the two numbers. Use them for the values with `zemax_`, which depend on it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.245355 | -1.74172E-06 | 6.94079E-09 | -6.54051E-11 | 2.04548E-13 | -3.48448E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1 | mm | 0.051 | printed | Yan, master's thesis, University of Arizona 2016, table 7.1 |
| bf_1 | back focus, from the last surface with power | position 1 | 38 | mm | 0.38 | printed | Yan, master's thesis, University of Arizona 2016, table 7.1 |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | Yan, master's thesis, University of Arizona 2016, table 7.1 |
| bf_2 | back focus, from the last surface with power | position 2 | 45.602 | mm | 0.182 | printed | Yan, master's thesis, University of Arizona 2016, table 7.1 |
| f_3 | focal length | position 3 | 16.2 | mm | 0.0648 | printed | Yan, master's thesis, University of Arizona 2016, table 7.1 |
| bf_3 | back focus, from the last surface with power | position 3 | 53.762 | mm | 0.215 | printed | Yan, master's thesis, University of Arizona 2016, table 7.1 |
| zemax_f | focal length, magnitude, in the image medium | position 1 | 9.137104 | mm | 0.00914 | zemax | Yang2016b.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity | position 1 | 38.10399 | mm | 0.0381 | zemax | Yang2016b.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Yang2016b.zmx` and
  `prescription_files/Yang2016b.txt`. They were converted by a script.
- The thesis was not available to the second reader, so the printed values were not compared with
  it. The numbers of the Zemax file agree.
- A second AI compared the numbers with the source and found no mistake. The source here is the Zemax
  file.
