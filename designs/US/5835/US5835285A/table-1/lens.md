# Lithography lens for 365 nm, NA 0.57, embodiment 1

- lens: US5835285A/table-1
- source: US5835285A
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.57
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for wafer steppers with the light of the i-line of a mercury lamp (365 nm), by
Nikon, from the patent "Projection optical system and exposure apparatus using the same". Six groups
of lenses, telecentric on both sides.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 94.97557 from surface 1.
- Stop: 15.585 behind surface 38, the middle of the space.
- Numerical aperture at the object 0.114.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 758.59372 | 18.01962 | 1.66638 |  |
| 2 | 273.07409 | 8 | air |  |
| 3 | 407.256 | 34.43806 | 1.53627 |  |
| 4 | -305.98082 | 0.5 | air |  |
| 5 | 200 | 36.31512 | 1.53627 |  |
| 6 | -950.8992 | 0.5 | air |  |
| 7 | 251.3567 | 36 | 1.53627 |  |
| 8 | -1111.201 | 5 | air |  |
| 9 | -3000 | 13 | 1.66638 |  |
| 10 | 103.53326 | 19.34714 | air |  |
| 11 | 583.43731 | 21.86239 | 1.53627 |  |
| 12 | -202.73262 | 3.71513 | air |  |
| 13 | -389.0755 | 13 | 1.53627 |  |
| 14 | 118.39346 | 25.82991 | air |  |
| 15 | -119.29984 | 13 | 1.53627 |  |
| 16 | 228.68065 | 35.35939 | air |  |
| 17 | -118.78231 | 15.61439 | 1.53627 |  |
| 18 | -2000 | 15 | air |  |
| 19 | -534.2197 | 30.58806 | 1.53627 |  |
| 20 | -172.96367 | 0.5 | air |  |
| 21 | -3045.959 | 30.55054 | 1.53627 |  |
| 22 | -252.31005 | 0.5 | air |  |
| 23 | 787.95642 | 31.3396 | 1.53627 |  |
| 24 | -470.11486 | 0.5 | air |  |
| 25 | 429.05519 | 31.10739 | 1.53627 |  |
| 26 | -1033.561 | 0.5 | air |  |
| 27 | 276.54228 | 29.82671 | 1.53627 |  |
| 28 | 3383.807 | 0.5 | air |  |
| 29 | 200.56082 | 25 | 1.53627 |  |
| 30 | 149.82206 | 51.17799 | air |  |
| 31 | 191.38232 | 25 | 1.53627 |  |
| 32 | 122.34204 | 25.15581 | air |  |
| 33 | -276.65501 | 13 | 1.66638 |  |
| 34 | -597.90043 | 9.14516 | air |  |
| 35 | -190.18194 | 13 | 1.66638 |  |
| 36 | 360.79756 | 3.7531 | air |  |
| 37 | 434.45763 | 13 | 1.53627 |  |
| 38 | 643.56408 | 31.17056 | air |  |
| 39 | -951.39487 | 20 | 1.66638 |  |
| 40 | 360.75541 | 3.46004 | air |  |
| 41 | 395.41239 | 33.29191 | 1.53627 |  |
| 42 | -229.24043 | 0.5 | air |  |
| 43 | 405.02177 | 21.76952 | 1.53627 |  |
| 44 | -1456.273 | 0.5 | air |  |
| 45 | 334.62149 | 34.87065 | 1.53627 |  |
| 46 | -316.02886 | 8.19653 | air |  |
| 47 | -226.66975 | 20 | 1.66638 |  |
| 48 | -421.19119 | 0.5 | air |  |
| 49 | 245.00959 | 27.62592 | 1.53627 |  |
| 50 | -6478.644 | 0.5 | air |  |
| 51 | 118.64887 | 24.82664 | 1.53627 |  |
| 52 | 182.84804 | 0.5 | air |  |
| 53 | 106.97354 | 29.80517 | 1.53627 |  |
| 54 | 305.86346 | 2.86446 | air |  |
| 55 | 330.12685 | 13 | 1.66638 |  |
| 56 | 65.69252 | 7.67289 | air |  |
| 57 | 76.63392 | 29.80077 | 1.53627 |  |
| 58 | -405.45793 | 2.41289 | air |  |
| 59 | -314.04117 | 20.4225 | 1.53627 |  |
| 60 | 1180.34006 | 22.68864 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the positive meniscus lens L45 and the negative lens L46. The table
  has no row for it. The rays of a telecentric image cross the axis near the front half of this
  space.
- Aperture: the patent gives the numerical aperture at the image, 0.57. The one at the object is
  calculated with the magnification.
- Field: 31.2 mm is the diameter on the wafer. The height is half of it.
- With NA 0.57 the path difference on the axis is 0.027 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
