# Lithography lens for 365 nm, NA 0.62, table 1

- lens: US5852490A/table-1
- source: US5852490A
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 32
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.62
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for wafer steppers with the light of the i-line of a mercury lamp (365 nm), by
Nikon, from the patent "Projection exposure method and apparatus". It is made so that the picture
hardly changes with the temperature and the air pressure.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 89.65 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.124.
- Field: image heights up to 15.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 24 | 1.61548 |  |
| 2 | -531.881 | 0.5 | air |  |
| 3 | 1104.059 | 18 | 1.61265 |  |
| 4 | 255.431 | 5.483 | air |  |
| 5 | 327.711 | 35.384 | 1.48858 |  |
| 6 | -359.443 | 0.5 | air |  |
| 7 | 185.781 | 30.655 | 1.61548 |  |
| 8 | 1322.182 | 1.132 | air |  |
| 9 | 168.786 | 20 | 1.61265 |  |
| 10 | 119.569 | 21.502 | air |  |
| 11 | 1072.143 | 19.611 | 1.48858 |  |
| 12 | -360 | 0.538 | air |  |
| 13 | infinity | 11.778 | 1.61548 |  |
| 14 | 109.248 | 22.806 | air |  |
| 15 | -326.667 | 19.026 | 1.61548 |  |
| 16 | 265.643 | 29.341 | air |  |
| 17 | -173.435 | 16.906 | 1.61548 |  |
| 18 | infinity | 1.476 | air |  |
| 19 | infinity | 28 | 1.61265 |  |
| 20 | -222.691 | 35.745 | air |  |
| 21 | -111.227 | 20 | 1.61265 |  |
| 22 | -192.996 | 0.633 | air |  |
| 23 | -279.097 | 29 | 1.61548 |  |
| 24 | -161.834 | 0.5 | air |  |
| 25 | -1975.662 | 28.206 | 1.61548 |  |
| 26 | -309.687 | 0.5 | air |  |
| 27 | 440.594 | 30.177 | 1.61548 |  |
| 28 | -880.644 | 0.5 | air |  |
| 29 | 238.555 | 28.012 | 1.61548 |  |
| 30 | 767.881 | 0.55 | air |  |
| 31 | 194.345 | 25 | 1.48858 |  |
| 32 | 276.46 | 4.315 | air |  |
| 33 | 347.485 | 15 | 1.61265 |  |
| 34 | 279.555 | 6.194 | air |  |
| 35 | 431.474 | 15.091 | 1.61548 |  |
| 36 | 115.261 | 32.234 | air |  |
| 37 | -206.306 | 11.776 | 1.61265 |  |
| 38 | 243.147 | 29.754 | air |  |
| 39 | -120.027 | 42.742 | 1.61265 |  |
| 40 | infinity | 1 | air |  |
| 41 | 1483.642 | 42.88 | 1.48858 |  |
| 42 | -179.843 | 1.416 | air |  |
| 43 | -2788.744 | 30.003 | 1.48858 |  |
| 44 | -265.715 | 0.846 | air |  |
| 45 | infinity | 8 | air |  |
| 46 | 380.423 | 36.2 | 1.61548 |  |
| 47 | -486.693 | 9.223 | air |  |
| 48 | -297.922 | 20 | 1.61265 |  |
| 49 | -543.66 | 5 | air |  |
| 50 | 322.369 | 20 | 1.61265 |  |
| 51 | 202.379 | 15.117 | air |  |
| 52 | 357.384 | 33 | 1.61548 |  |
| 53 | -2968.481 | 0.5 | air |  |
| 54 | 199.918 | 33.785 | 1.48858 |  |
| 55 | 772.323 | 0.5 | air |  |
| 56 | 159.448 | 35.451 | 1.48858 |  |
| 57 | 254.318 | 0.5 | air |  |
| 58 | 129.479 | 42.998 | 1.48858 |  |
| 59 | 4229.259 | 0.5 | air |  |
| 60 | 1082.306 | 15 | 1.61265 |  |
| 61 | 74.634 | 28.943 | air |  |
| 62 | 78.815 | 28.615 | 1.61548 |  |
| 63 | 3000 | 2.102 | air |  |
| 64 | infinity | 15.007 | 1.61265 |  |
| 65 | 820.248 | 21.34773 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.62. The one at the object is
  calculated with the magnification.
- Total length: the patent prints 1200, the table adds up to 1200.46. One thickness may have a small
  misprint that was not found.
- Stop: the text says it lies in the fifth group, behind its second lens. The table has no row for
  it.
- Field: 31.2 mm is the diameter on the wafer. The height is half of it.
- Last thickness: the patent prints 21.655. The paraxial image of the table lies at 21.348, and the
  last thickness is that.
- Second patent: the index of the lens with surfaces 3 and 4 is printed as 1.61548, but the columns
  for its expansion and heating are those of the glass with 1.61265. US5920379A prints 1.61265 in
  the same table, and this is used. The magnification then comes closer to the printed one.
- With NA 0.62 the path difference on the axis is 0.49 of a wavelength, so the table is right apart
  from small misprints.
- The table was read by an AI from the text of the patent and traced before it was taken.
