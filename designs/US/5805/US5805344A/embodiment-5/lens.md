# Lithography lens for 248 nm, NA 0.62

- lens: US5805344A/embodiment-5
- source: US5805344A
- example: Fifth embodiment, in text.md
- type: lithography, lenses
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.62
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Five or six groups of lenses,
all of fused silica. The last lens has an aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 138.409 from surface 1.
- Stop: not given in the text. Use surface 30. No expected value depends on it.
- Numerical aperture at the object 0.155.
- Field: image heights up to 9.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 930.3 | 23.651 | 1.5084 |  |
| 2 | -278.6119 | 0.903 | air |  |
| 3 | 223.9529 | 64.885 | 1.5084 |  |
| 4 | -615.0526 | 0.837 | air |  |
| 5 | 338.2442 | 5.968 | 1.5084 |  |
| 6 | 119.1255 | 18.26 | air |  |
| 7 | -457.7663 | 6.722 | 1.5084 |  |
| 8 | 521.2617 | 15.918 | air |  |
| 9 | -470.3372 | 11.159 | 1.5084 |  |
| 10 | 329.2273 | 32.346 | air |  |
| 11 | -79.8352 | 11.143 | 1.5084 |  |
| 12 | 545.0078 | 7.974 | air |  |
| 13 | 7884.3462 | 44.592 | 1.5084 |  |
| 14 | -155.3686 | 0.86 | air |  |
| 15 | 560.123 | 43.244 | 1.5084 |  |
| 16 | -235.1212 | 0.854 | air |  |
| 17 | 493.3688 | 29.453 | 1.5084 |  |
| 18 | -576.3608 | 0.854 | air |  |
| 19 | 413.6605 | 22.508 | 1.5084 |  |
| 20 | -1827.7591 | 0.854 | air |  |
| 21 | 210.0563 | 23.049 | 1.5084 |  |
| 22 | 787.2641 | 71.559 | air |  |
| 23 | -855.8139 | 8.109 | 1.5084 |  |
| 24 | 98.8737 | 27.165 | air |  |
| 25 | -153.2442 | 10.669 | 1.5084 |  |
| 26 | 417.3767 | 52.341 | air |  |
| 27 | -72.4729 | 10.968 | 1.5084 |  |
| 28 | 2643.0756 | 11.192 | air |  |
| 29 | -322.1126 | 22.704 | 1.5084 |  |
| 30 | -137.8365 | 1.279 | air |  |
| 31 | -5876.7456 | 34.318 | 1.5084 |  |
| 32 | -147.0938 | 0.854 | air |  |
| 33 | 628.2663 | 32.223 | 1.5084 |  |
| 34 | -345.6471 | 0.854 | air |  |
| 35 | 243.4254 | 26.062 | 1.5084 |  |
| 36 | 1821.2525 | 0.854 | air |  |
| 37 | 156.8171 | 36.395 | 1.5084 |  |
| 38 | 338.0123 | 0.855 | air |  |
| 39 | 104.702 | 64.828 | 1.5084 |  |
| 40 | 72.3277 | 51.845 | air |  |
| 41 | 45.4012 | 20.617 | 1.5084 |  |
| 42 | 98.9903 | 9.87 | air | asphere |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 42 | -0.33753 | 6.179381E-08 | -3.925351E-10 | 1.585343E-12 | -1.843319E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.62 |  | 0.0062 | printed | text |
| image | paraxial image behind the last surface of the table |  | 9.87 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 30 the middle rays reach the image nearly straight, so that is the best guess.
- The conic constant k of the patent is 1 + K here: it prints 0.66247, and K is -0.33753. Read as K
  itself, the blur at the edge of the field would be 8 micrometers instead of 0.9.
- Aperture: the numerical aperture 0.62 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 19.8 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
