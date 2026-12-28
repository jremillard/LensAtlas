# Fisheye zoom lens, 11 elements, 9.2 to 16.1 mm, f/2.8 to 3.5 (Yan2017)

- lens: LensLibrary/Yan2017
- source: LensLibrary
- example: LensLibrary design Yan2017
- type: fisheye zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: catalog glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2 to 16.1
- f_number: 2.8 to 3.5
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
- Stop: surface 11.
- Aperture: see the table.
- Fields, field angle in deg, in y: 0, 30, 60, 90.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Rays are aimed at the stop. It is filled for every field up to the height of the real edge ray of the
  axial beam.
- Image: surface 21, plane.

| position | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|
| 1 | 2.8 | 90 | 24.985 | 38 |
| 2 | 3 | 90 | 17.3 | 40.791 |
| 3 | 3.5 | 90 | 2.009 | 50.463 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | 97 | 5 | air | 46.04 |  |
| 2 | sphere | 92.031 | 2.237 | N-LAK34 | 34.38 |  |
| 3 | even asphere | 17.647 | 22.819 | air | 18.84 | asphere |
| 4 | sphere | -43.924 | 1.999 | N-PSK53A | 15.49 |  |
| 5 | sphere | 25.754 | 6.788 | SF6 | 13.8 |  |
| 6 | sphere | 245.219 | 4.811 | air | 13.07 |  |
| 7 | sphere | -23.732 | 8.001 | N-LASF45 | 12.79 |  |
| 8 | sphere | -34.205 | d8 | air | 13.69 |  |
| 9 | sphere | 21.396 | 2 | N-SSK8 | 8.672 |  |
| 10 | sphere | 40.422 | 5.122 | air | 8.39 |  |
| 11 | sphere | infinity | 0.964 | air | 7.082 | stop |
| 12 | even asphere | 175.333 | 0.976 | N-LAK10 | 7.379 | asphere |
| 13 | sphere | 43.311 | 0 | air | 7.651 |  |
| 14 | sphere | 29.529 | 7.749 | N-BK10 | 7.829 |  |
| 15 | sphere | -10.137 | 0.999 | N-LASF44 | 8.277 |  |
| 16 | sphere | -41.349 | 2.504 | SF2 | 9.722 |  |
| 17 | sphere | -13.753 | 0 | air | 9.625 |  |
| 18 | sphere | -147.83 | 3 | N-PK52A | 9.712 |  |
| 19 | sphere | -16.121 | 2 | SF6 | 9.714 |  |
| 20 | sphere | -36.9 | d20 | air | 10.29 | to the image |
| 21 | sphere | infinity |  |  | 12.02 | image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.183 | -2.772E-06 | 1.76E-08 | -1.188E-10 | 3.339E-13 | -4.16E-16 |
| 12 | 0 | -2.944E-05 | -6.658E-08 | 2.457E-10 | 0 | 0 |

| material | 0.4861327 um | 0.5875618 um | 0.6562725 um |
|---|---|---|---|
| N-LAK34 | 1.7384689 | 1.7291601 | 1.7250897 |
| N-PSK53A | 1.6247815 | 1.6180001 | 1.6150323 |
| SF6 | 1.8277521 | 1.8051821 | 1.7960919 |
| N-LASF45 | 1.8172629 | 1.8010702 | 1.7943581 |
| N-SSK8 | 1.6264075 | 1.6177282 | 1.6140106 |
| N-LAK10 | 1.7299485 | 1.720028 | 1.715725 |
| N-BK10 | 1.5029566 | 1.497821 | 1.4955214 |
| N-LASF44 | 1.8163026 | 1.8041999 | 1.7990083 |
| SF2 | 1.6612313 | 1.6476891 | 1.6420962 |
| N-PK52A | 1.5012294 | 1.4970001 | 1.4951395 |

Refractive index at each wavelength, from the Zemax report of the LensLibrary. Use these numbers if the package has no such glass.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2 | mm | 0.051 | printed | Yan and Sasian, Optical Engineering 56(9) 095103, 2017 |
| bf_1 | back focus, from the last surface with power | position 1 | 38 | mm | 0.38 | printed | Yan and Sasian, Optical Engineering 56(9) 095103, 2017 |
| ih_1 | image height of the chief ray, magnitude | position 1, 90 deg | 12 | mm | 0.24 | printed | Yan and Sasian, Optical Engineering 56(9) 095103, 2017 |
| f_2 | focal length | position 2 | 10.8 | mm | 0.051 | printed | Yan and Sasian, Optical Engineering 56(9) 095103, 2017 |
| bf_2 | back focus, from the last surface with power | position 2 | 40.791 | mm | 0.163 | printed | Yan and Sasian, Optical Engineering 56(9) 095103, 2017 |
| ih_2 | image height of the chief ray, magnitude | position 2, 90 deg | 14.1 | mm | 0.282 | printed | Yan and Sasian, Optical Engineering 56(9) 095103, 2017 |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | Yan and Sasian, Optical Engineering 56(9) 095103, 2017 |
| bf_3 | back focus, from the last surface with power | position 3 | 50.463 | mm | 0.202 | printed | Yan and Sasian, Optical Engineering 56(9) 095103, 2017 |
| ih_3 | image height of the chief ray, magnitude | position 3, 90 deg | 21.6 | mm | 0.432 | printed | Yan and Sasian, Optical Engineering 56(9) 095103, 2017 |
| zemax_f | focal length, magnitude, in the image medium | position 1 | 9.230108 | mm | 0.00923 | zemax | Yan2017a.txt |
| zemax_bf | paraxial image distance from the last surface before the image, object at infinity | position 1 | 37.95347 | mm | 0.038 | zemax | Yan2017a.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/Yan2017.zmx` and
  `prescription_files/Yan2017a.txt`. They were converted by a script.
- A second AI compared the numbers with the source and corrected: size of the stop that the rays fill.
- The paper is not free, so its printed values could not be compared a second time.
