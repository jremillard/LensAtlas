# Lithography lens for 248 nm, NA 0.8, 3 aspheric surfaces

- lens: US7154677B2/table-4
- source: US7154677B2
- example: Table 4, FIG. 8, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.8
- wavelength_um: 0.24838
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The beam has three wide
and two narrow places. It has 29 lenses, all of quartz glass. The aspheric surfaces sit where the
beam is narrow or where the lenses are small, because small aspheric surfaces are easier to make and
to test.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.38 nm, the wavelength of the patent: SiO2 1.50838.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 43.4557 from surface 1.
- Stop: surface 44.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.605.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -273.19566 | 7 | SiO2 |  |
| 2 | -277.09708 | 0.7 | air |  |
| 3 | -861.38886 | 8.9922 | SiO2 |  |
| 4 | -339.26281 | 0.7 | air |  |
| 5 | 118124.13719 | 11.2867 | SiO2 |  |
| 6 | -365.70154 | 0.7 | air |  |
| 7 | 685.10936 | 13.1651 | SiO2 |  |
| 8 | -485.98278 | 0.7 | air |  |
| 9 | 387.56973 | 17.2335 | SiO2 |  |
| 10 | -473.09537 | 0.7 | air | asphere |
| 11 | 268.03965 | 9.9216 | SiO2 |  |
| 12 | 149.12863 | 23.8122 | air |  |
| 13 | -184.82383 | 7 | SiO2 |  |
| 14 | 176.80719 | 21.4194 | air |  |
| 15 | -186.59114 | 7 | SiO2 |  |
| 16 | 218.7357 | 29.5024 | air |  |
| 17 | -129.31068 | 7 | SiO2 |  |
| 18 | -531.44773 | 17.2306 | air | asphere |
| 19 | -307.52016 | 22.4527 | SiO2 |  |
| 20 | -148.36184 | 0.7 | air |  |
| 21 | -1302.18676 | 41.0516 | SiO2 |  |
| 22 | -162.48723 | 0.7 | air |  |
| 23 | 621.16978 | 41.1387 | SiO2 |  |
| 24 | -294.49119 | 0.7 | air |  |
| 25 | 160.06951 | 49.7378 | SiO2 |  |
| 26 | -2770.71439 | 0.7 | air | asphere |
| 27 | 152.16529 | 16.7403 | SiO2 |  |
| 28 | 106.43165 | 39.9369 | air |  |
| 29 | -530.55958 | 7 | SiO2 |  |
| 30 | 170.63853 | 31.4993 | air |  |
| 31 | -164.61084 | 7 | SiO2 |  |
| 32 | 262.65931 | 36.2904 | air |  |
| 33 | -113.57141 | 8.4328 | SiO2 |  |
| 34 | 772.56149 | 21.7682 | air |  |
| 35 | -278.33295 | 16.489 | SiO2 |  |
| 36 | -198.24799 | 0.8689 | air |  |
| 37 | -3464.64038 | 37.59 | SiO2 |  |
| 38 | -214.63481 | 1.1929 | air |  |
| 39 | 2970.07848 | 32.3261 | SiO2 |  |
| 40 | -350.93217 | 2.5303 | air |  |
| 41 | 1499.34256 | 25.8265 | SiO2 |  |
| 42 | -561.19644 | 0 | air |  |
| 43 | infinity | 0.751 | air |  |
| 44 | infinity | 0 | air | diaphragm |
| 45 | 821.09016 | 39.5191 | SiO2 |  |
| 46 | -1995.20557 | 0.7 | air |  |
| 47 | 337.02437 | 41.8147 | SiO2 |  |
| 48 | -659.23025 | 25.0233 | air |  |
| 49 | -242.66564 | 7 | SiO2 |  |
| 50 | -891.1939 | 9.7905 | air |  |
| 51 | -492.17516 | 41.0678 | SiO2 |  |
| 52 | -242.55195 | 0.7 | air |  |
| 53 | 145.04614 | 37.2406 | SiO2 |  |
| 54 | 406.88892 | 0.7008 | air |  |
| 55 | 119.3128 | 31.5532 | SiO2 |  |
| 56 | 249.69473 | 15.2917 | air |  |
| 57 | 1411.93157 | 7.87 | SiO2 |  |
| 58 | 281.90273 | 0.7011 | air |  |
| 59 | 143.95136 | 55.0835 | SiO2 |  |
| 60 | 404.1398 | 15 | air |  |
| 61 | infinity | 0.0001 | air |  |

SiO2 is fused silica with the index 1.50838.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 10 | 0 | -9.7452539E-08 | 3.2591079E-12 | 9.7426255E-17 | -8.46124E-21 | -1.2332031E-24 | 1.4443713E-28 |
| 18 | -45.321787 | 1.2027601E-08 | -1.6206398E-12 | -4.1686011E-16 | 3.8440137E-20 | -1.5095918E-24 | -8.4812561E-29 |
| 26 | 0 | 5.3144137E-09 | 2.1837618E-13 | 2.2801998E-19 | -8.7807963E-22 | 4.2592446E-26 | -8.5709164E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | 0.0001 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table starts at a plane between the mask and the first lens. The distance from the mask to it
  is not printed; 32 mm gives the printed length of 1000 mm from mask to wafer.
- The index of the glass is not printed. The usual values for this wavelength are used, and they
  give the right image.
- A gas is not named in this table, so air is taken.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: the printed diagonal of the image field is 27.21 mm. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
