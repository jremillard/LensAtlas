# Lithography lens for the i line (365 nm), NA 0.6

- lens: US5856884A/embodiment-1
- source: US5856884A
- example: First embodiment, Table 1, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.36501
- reading: AI

## Description

A lens for wafer steppers and scanners, by Nikon, for the ultraviolet light of a mercury lamp. It
makes the picture of the reticle five times smaller. Six groups of lenses of several kinds of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365.01 nm, the wavelength of the patent.

## System

- Object at a distance of 89.000045 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.12.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1144.7585 | 27.410849 | 1.612652 |  |
| 2 | 271.2553 | 10.984919 | air |  |
| 3 | 600.62206 | 28.621843 | 1.615481 |  |
| 4 | -458.3107 | 0.5 | air |  |
| 5 | 802.26191 | 26.586853 | 1.615481 |  |
| 6 | -500.79596 | 0.5 | air |  |
| 7 | 137.46683 | 27.212316 | 1.615481 |  |
| 8 | 128.42807 | 18.422219 | air |  |
| 9 | 304.5983 | 48.320418 | 1.488581 |  |
| 10 | -307.99411 | 0.5 | air |  |
| 11 | infinity | 36.037927 | 1.615481 |  |
| 12 | 112.34253 | 16.69509 | air |  |
| 13 | infinity | 18 | 1.612652 |  |
| 14 | 152.8543 | 26.508704 | air |  |
| 15 | -115.84894 | 34.815296 | 1.612652 |  |
| 16 | infinity | 16.539737 | air |  |
| 17 | -182.51423 | 27.991098 | 1.612652 |  |
| 18 | -165.54155 | 0.5 | air |  |
| 19 | -360.03006 | 19.630299 | 1.615481 |  |
| 20 | -245.77406 | 0.5 | air |  |
| 21 | 824.17251 | 45.272308 | 1.615481 |  |
| 22 | -229.8203 | 0.5 | air |  |
| 23 | 233.8899 | 28.000523 | 1.615481 |  |
| 24 | 596.10936 | 15.965497 | air |  |
| 25 | 231.00726 | 36.707058 | 1.612652 |  |
| 26 | 1081.78053 | 34.33876 | air |  |
| 27 | 2114.89816 | 31.969716 | 1.612652 |  |
| 28 | 120.56227 | 29.239386 | air |  |
| 29 | -151.35103 | 25.461456 | 1.612652 |  |
| 30 | infinity | 17.776209 | air |  |
| 31 | -125.38009 | 26.88832 | 1.612652 |  |
| 32 | infinity | 4.82807 | air |  |
| 33 | -684.88593 | 30.546295 | 1.488581 |  |
| 34 | -163.57141 | 18 | air |  |
| 35 | infinity | 18 | air | stop |
| 36 | infinity | 28.453016 | 1.615481 |  |
| 37 | -314.79828 | 0.5 | air |  |
| 38 | 579.45101 | 33.296714 | 1.615481 |  |
| 39 | -516.1663 | 0.5 | air |  |
| 40 | 310.62515 | 37.078372 | 1.615481 |  |
| 41 | -949.5107 | 6.479626 | air |  |
| 42 | -474.79775 | 18 | 1.612652 |  |
| 43 | 243.02728 | 0.5 | air |  |
| 44 | 229.41587 | 35.370733 | 1.615481 |  |
| 45 | infinity | 0.5 | air |  |
| 46 | 173.10205 | 35.489139 | 1.488581 |  |
| 47 | 899.47206 | 0.5 | air |  |
| 48 | 115.90429 | 33.487865 | 1.488581 |  |
| 49 | 279.51689 | 4.712235 | air |  |
| 50 | 496.73061 | 18 | 1.612652 |  |
| 51 | 76.07079 | 7.772481 | air |  |
| 52 | 103.10498 | 27.164383 | 1.488581 |  |
| 53 | infinity | 3.991213 | air |  |
| 54 | infinity | 27.634734 | 1.612652 |  |
| 55 | 98.69663 | 0.5 | air |  |
| 56 | 67.53524 | 21.798277 | 1.612652 |  |
| 57 | infinity | 19.499948 | air |  |

The number in the material column is the index at 365.01 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 19.499948 | mm | 0.078 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the index behind surface 56 is printed as 1.612252. The other lenses of this glass
  have 1.612652, and the path difference is ten times smaller with it.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the field on the wafer, 31.2 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
