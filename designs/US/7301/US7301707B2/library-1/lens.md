# Lithography, lenses, 31 elements

- lens: US7301707B2/library-1
- source: US7301707B2
- example: LensLibrary design 7301707
- type: lithography, lenses
- elements: 31
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.275 at the object
- object_field_mm: 53
- wavelength_um: 0.193
- reading: LensLibrary

## Description

A projection lens for immersion lithography with an intermediate image, from the patent "Projection
optical system and method".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at a distance of 40 from surface 1.
- Stop: surface 55.
- Numerical aperture at the object 0.275. It is the sine of the real edge ray from the axial object
  point. The height of that ray at surface 55 is the radius of the stop, about 121.0, and rays of
  the other fields are aimed at that stop.
- Fields, object height in mm, in y: 0, 37.5, 53.
- Wavelengths: 0.193 um. The main one is 0.193 um.
- Image: surface 64, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | 1.56049116 / 0 | 64.53 |  |
| 2 | sphere | infinity | 1 | air | 66.33 |  |
| 3 | even asphere | 1188.659668 | 21.46822252 | 1.56049116 / 0 | 67.83 | asphere |
| 4 | sphere | -325.0555043 | 1 | air | 68.74 |  |
| 5 | sphere | 155.6170068 | 22.93493455 | 1.56049116 / 0 | 69.28 |  |
| 6 | sphere | 727.5368848 | 18.17488923 | air | 67.71 |  |
| 7 | sphere | -192.6460341 | 14.99982861 | 1.56049116 / 0 | 67.13 |  |
| 8 | even asphere | 273.8813649 | 50.66551284 | air | 67.6 | asphere |
| 9 | sphere | -77.02075169 | 45.51634101 | 1.56049116 / 0 | 67.89 |  |
| 10 | sphere | -114.6046491 | 1 | air | 92.16 |  |
| 11 | sphere | -109987.496 | 40.29374493 | 1.56049116 / 0 | 107.2 |  |
| 12 | sphere | -208.7613643 | 1 | air | 109.1 |  |
| 13 | sphere | 312.0471137 | 37.89677155 | 1.56049116 / 0 | 108 |  |
| 14 | even asphere | -391.3797162 | 1 | air | 106.6 | asphere |
| 15 | sphere | 140.7924016 | 38.27990576 | 1.56049116 / 0 | 94.43 |  |
| 16 | sphere | 595.0443289 | 1 | air | 90.33 |  |
| 17 | sphere | 89.63671185 | 32.20487685 | 1.56049116 / 0 | 70.64 |  |
| 18 | sphere | 111.6083468 | 19.05422266 | air | 58.33 |  |
| 19 | even asphere | -429.3970843 | 18.20965687 | 1.56049116 / 0 | 57.08 | asphere |
| 20 | sphere | 98.22607778 | 50.23232518 | air | 41.56 |  |
| 21 | sphere | -61.70330711 | 11.99990443 | 1.56049116 / 0 | 37.97 |  |
| 22 | sphere | 1661.483398 | 49.69152585 | air | 47.51 |  |
| 23 | sphere | -344.8296657 | 42.08524402 | 1.56049116 / 0 | 75.39 |  |
| 24 | sphere | -107.6719099 | 1 | air | 81.92 |  |
| 25 | sphere | 227.6512214 | 37.73533394 | 1.56049116 / 0 | 96.45 |  |
| 26 | sphere | -971.2940056 | 1 | air | 96.16 |  |
| 27 | sphere | 2411.309899 | 35.2310611 | 1.56049116 / 0 | 95.43 |  |
| 28 | even asphere | -172.4704939 | 1 | air | 94.55 | asphere |
| 29 | sphere | 127.1992829 | 35.97958503 | 1.56049116 / 0 | 77.64 |  |
| 30 | sphere | 590.6400035 | 22.42016061 | air | 71.12 |  |
| 31 | sphere | -1136.135889 | 11.99985046 | 1.56049116 / 0 | 59 |  |
| 32 | sphere | 97.96584013 | 33.04815098 | air | 49.27 |  |
| 33 | sphere | -150.9556376 | 11.99973732 | 1.56049116 / 0 | 46.68 |  |
| 34 | even asphere | 119.446001 | 28.70476687 | air | 48.39 | asphere |
| 35 | sphere | -169.1016846 | 30.81084407 | 1.56049116 / 0 | 52.97 |  |
| 36 | sphere | -143.5569409 | 1 | air | 63.71 |  |
| 37 | sphere | 6059.614308 | 27.24063 | 1.56049116 / 0 | 71.53 |  |
| 38 | sphere | -198.1522031 | 1 | air | 74.96 |  |
| 39 | even asphere | 237.2668703 | 35.7445933 | 1.56049116 / 0 | 83.65 | asphere |
| 40 | sphere | -432.8177982 | 1 | air | 83.4 |  |
| 41 | sphere | 118.4625719 | 35.48860086 | 1.56049116 / 0 | 78.57 |  |
| 42 | sphere | 685.595455 | 33.01714784 | air | 74.98 |  |
| 43 | sphere | 428.9175801 | 12 | 1.56049116 / 0 | 57.41 |  |
| 44 | sphere | 227.0442909 | 20.50999754 | air | 52.05 |  |
| 45 | even asphere | -102.0675639 | 10 | 1.56049116 / 0 | 51.3 | asphere |
| 46 | sphere | 101.5573487 | 41.52513353 | air | 49.4 |  |
| 47 | sphere | -59.06191836 | 22.76852855 | 1.56049116 / 0 | 49.77 |  |
| 48 | even asphere | -1043.526546 | 16.2904544 | air | 78.03 | asphere |
| 49 | sphere | -178.9359077 | 32.5557725 | 1.56049116 / 0 | 79.47 |  |
| 50 | sphere | -106.364609 | 1 | air | 85.79 |  |
| 51 | sphere | -632.4351881 | 39.07925288 | 1.56049116 / 0 | 107.1 |  |
| 52 | sphere | -174.9870081 | 1 | air | 110.8 |  |
| 53 | sphere | 2805.478185 | 38.63664374 | 1.56049116 / 0 | 121.3 |  |
| 54 | sphere | -294.4022208 | 14 | air | 122.6 |  |
| 55 | sphere | infinity | -13 | air | 121 | stop |
| 56 | even asphere | 341.5155942 | 41.97386768 | 1.56049116 / 0 | 122 | asphere |
| 57 | sphere | -613.0126769 | 1 | air | 121.7 |  |
| 58 | sphere | 186.2215736 | 40.34355181 | 1.56049116 / 0 | 113.5 |  |
| 59 | sphere | 854.1074174 | 0.999662417 | air | 110.3 |  |
| 60 | sphere | 118.2103526 | 35.19025222 | 1.56049116 / 0 | 91.46 |  |
| 61 | sphere | 221.690972 | 1 | air | 85.11 |  |
| 62 | sphere | 93.83936133 | 85.99875242 | 1.56049116 / 0 | 70.31 |  |
| 63 | sphere | infinity | 1.99981835 | 1.4368 / 0 | 15.67 | to the image |
| 64 | sphere | infinity |  |  | 13.25 | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.70001135E-08 | 9.76737496E-12 | 8.19029831E-17 | 8.8489322E-20 | -1.7615685E-23 | 1.45768927E-27 |
| 8 | 0 | -2.34985768E-08 | 5.68067165E-12 | -1.05424515E-15 | 2.80117106E-19 | -4.74649134E-23 | 3.78500346E-27 |
| 14 | 0 | 4.54530065E-08 | -2.99107441E-13 | 2.61057788E-17 | -2.36906603E-23 | 2.4067924E-26 | -9.43516736E-31 |
| 19 | 0 | 2.63529568E-07 | -1.38048336E-11 | 9.4723016E-16 | -1.39516446E-19 | 3.34855694E-23 | -2.54330536E-27 |
| 28 | 0 | 8.72339285E-08 | -5.87555973E-13 | 3.69484334E-17 | -8.29838683E-22 | 2.81154546E-26 | 1.10167667E-31 |
| 34 | 0 | -3.07715536E-08 | 2.82667732E-12 | -3.58560604E-15 | 4.34984764E-19 | -7.279143E-24 | -1.84976566E-27 |
| 39 | 0 | 5.07196594E-08 | 1.34564781E-12 | -7.71337598E-17 | -4.89233493E-21 | 2.48728554E-25 | -1.07698735E-30 |
| 45 | 0 | 2.1735687E-07 | -3.86297236E-11 | 4.28396866E-15 | 3.30679772E-19 | -1.45958266E-22 | -4.83946076E-27 |
| 48 | 0 | 4.82747886E-09 | -7.95248576E-12 | 9.14513271E-16 | -4.70224273E-20 | -3.1982882E-25 | 6.6642471E-29 |
| 56 | 0 | -8.46890011E-09 | -8.66270386E-14 | -2.0635962E-18 | 7.65545904E-23 | -3.32533536E-28 | -2.6921034E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h_1 | largest height at surface 1 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 64.526 | mm | 0.645 | printed | table 1 |
| h_2 | largest height at surface 2 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 66.329 | mm | 0.663 | printed | table 1 |
| h_3 | largest height at surface 3 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 67.83 | mm | 0.678 | printed | table 1 |
| h_4 | largest height at surface 4 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 68.736 | mm | 0.687 | printed | table 1 |
| h_5 | largest height at surface 5 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 69.283 | mm | 0.693 | printed | table 1 |
| h_6 | largest height at surface 6 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 67.71 | mm | 0.677 | printed | table 1 |
| h_7 | largest height at surface 7 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 67.126 | mm | 0.671 | printed | table 1 |
| h_8 | largest height at surface 8 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 67.6 | mm | 0.676 | printed | table 1 |
| h_9 | largest height at surface 9 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 67.888 | mm | 0.679 | printed | table 1 |
| h_10 | largest height at surface 10 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 92.155 | mm | 0.922 | printed | table 1 |
| h_11 | largest height at surface 11 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 107.213 | mm | 1.07 | printed | table 1 |
| h_12 | largest height at surface 12 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 109.107 | mm | 1.09 | printed | table 1 |
| h_13 | largest height at surface 13 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 107.966 | mm | 1.08 | printed | table 1 |
| h_14 | largest height at surface 14 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 106.562 | mm | 1.07 | printed | table 1 |
| h_15 | largest height at surface 15 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 94.431 | mm | 0.944 | printed | table 1 |
| h_16 | largest height at surface 16 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 90.332 | mm | 0.903 | printed | table 1 |
| h_17 | largest height at surface 17 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 70.645 | mm | 0.706 | printed | table 1 |
| h_18 | largest height at surface 18 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 58.33 | mm | 0.583 | printed | table 1 |
| h_19 | largest height at surface 19 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 57.08 | mm | 0.571 | printed | table 1 |
| h_20 | largest height at surface 20 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 41.561 | mm | 0.416 | printed | table 1 |
| h_21 | largest height at surface 21 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 37.972 | mm | 0.38 | printed | table 1 |
| h_22 | largest height at surface 22 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 47.513 | mm | 0.475 | printed | table 1 |
| h_23 | largest height at surface 23 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 75.077 | mm | 0.751 | printed | table 1 |
| h_24 | largest height at surface 24 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 81.492 | mm | 0.815 | printed | table 1 |
| h_25 | largest height at surface 25 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 96.198 | mm | 0.962 | printed | table 1 |
| h_26 | largest height at surface 26 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 96.695 | mm | 0.967 | printed | table 1 |
| h_27 | largest height at surface 27 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 96.779 | mm | 0.968 | printed | table 1 |
| h_28 | largest height at surface 28 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 96.697 | mm | 0.967 | printed | table 1 |
| h_29 | largest height at surface 29 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 83.764 | mm | 0.838 | printed | table 1 |
| h_30 | largest height at surface 30 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 79.423 | mm | 0.794 | printed | table 1 |
| h_31 | largest height at surface 31 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 69.651 | mm | 0.697 | printed | table 1 |
| h_32 | largest height at surface 32 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 58.175 | mm | 0.582 | printed | table 1 |
| h_33 | largest height at surface 33 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 57.812 | mm | 0.578 | printed | table 1 |
| h_34 | largest height at surface 34 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 59.976 | mm | 0.6 | printed | table 1 |
| h_35 | largest height at surface 35 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 60.862 | mm | 0.609 | printed | table 1 |
| h_36 | largest height at surface 36 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 71.166 | mm | 0.712 | printed | table 1 |
| h_37 | largest height at surface 37 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 78.835 | mm | 0.788 | printed | table 1 |
| h_38 | largest height at surface 38 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 80.968 | mm | 0.81 | printed | table 1 |
| h_39 | largest height at surface 39 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 84.978 | mm | 0.85 | printed | table 1 |
| h_40 | largest height at surface 40 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 83.945 | mm | 0.839 | printed | table 1 |
| h_41 | largest height at surface 41 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 78.566 | mm | 0.786 | printed | table 1 |
| h_42 | largest height at surface 42 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 74.975 | mm | 0.75 | printed | table 1 |
| h_43 | largest height at surface 43 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 57.406 | mm | 0.574 | printed | table 1 |
| h_44 | largest height at surface 44 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 52.054 | mm | 0.521 | printed | table 1 |
| h_45 | largest height at surface 45 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 51.298 | mm | 0.513 | printed | table 1 |
| h_46 | largest height at surface 46 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 49.401 | mm | 0.494 | printed | table 1 |
| h_47 | largest height at surface 47 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 49.766 | mm | 0.498 | printed | table 1 |
| h_48 | largest height at surface 48 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 78.032 | mm | 0.78 | printed | table 1 |
| h_49 | largest height at surface 49 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 79.473 | mm | 0.795 | printed | table 1 |
| h_50 | largest height at surface 50 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 85.792 | mm | 0.858 | printed | table 1 |
| h_51 | largest height at surface 51 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 107.073 | mm | 1.07 | printed | table 1 |
| h_52 | largest height at surface 52 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 110.79 | mm | 1.11 | printed | table 1 |
| h_53 | largest height at surface 53 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 121.294 | mm | 1.21 | printed | table 1 |
| h_54 | largest height at surface 54 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 122.565 | mm | 1.23 | printed | table 1 |
| h_55 | largest height at surface 55 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 120.985 | mm | 1.21 | printed | table 1 |
| h_56 | largest height at surface 56 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 121.957 | mm | 1.22 | printed | table 1 |
| h_57 | largest height at surface 57 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 121.709 | mm | 1.22 | printed | table 1 |
| h_58 | largest height at surface 58 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 113.484 | mm | 1.13 | printed | table 1 |
| h_59 | largest height at surface 59 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 110.285 | mm | 1.1 | printed | table 1 |
| h_60 | largest height at surface 60 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 91.465 | mm | 0.915 | printed | table 1 |
| h_61 | largest height at surface 61 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 85.108 | mm | 0.851 | printed | table 1 |
| h_62 | largest height at surface 62 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 70.31 | mm | 0.703 | printed | table 1 |
| h_63 | largest height at surface 63 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 15.666 | mm | 0.157 | printed | table 1 |
| h_64 | largest height at surface 64 | chief ray and rays at the top, bottom and side edge of the stop, all fields | 13.25 | mm | 0.133 | printed | table 1 |
| na_at_the_object | NA at the object |  | 0.275 |  | 0.00275 | printed | first embodiment |
| na_at_the_image | NA at the image |  | 1.1 |  | 0.051 | printed | first embodiment |
| magnification | magnification |  | 0.25 |  | 0.0051 | printed | first embodiment |
| sa | longitudinal spherical aberration of the intermediate image |  | 13 | mm | 0.5 | printed | first embodiment |
| magnification_to_intermediate_image | magnification to intermediate image |  | -1.032 |  | 0.0103 | printed | first embodiment |
| na_at_intermediate_image | NA at intermediate image | paraxial: NA at the object over the magnification to the intermediate image | 0.267 |  | 0.00267 | printed | first embodiment |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- Look again: the blur grows from 0.6 um on the axis to 4 to 5 um at the edge of the field. No
  single misprint was found that explains it.
- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/7301707.zmx` and
  `prescription_files/7301707.txt`. They were converted by a script.
- The heights of table 1 are those of four rays per field: the chief ray and the rays at the top, the
  bottom and the side of the stop. All 63 fit then. Over the full beam, nine of them are 2 to 8% larger.
- **Corrected** after the patent: the wavelength is 193 nm, the water has index 1.4368 and thickness
  1.99981835, the NA is 0.275 at the object and the stop is surface 55. The Zemax report of the
  library has the values before the correction, so it is not used here.
- A second AI compared the numbers with the source and corrected: number of elements.
