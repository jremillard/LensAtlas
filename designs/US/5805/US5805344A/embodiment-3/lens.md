# Lithography lens for 248 nm, NA 0.6

- lens: US5805344A/embodiment-3
- source: US5805344A
- example: Third embodiment, in text.md
- type: lithography, lenses
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Five or six groups of lenses,
all of fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 110.356 from surface 1.
- Stop: not given in the text. Use surface 31. No expected value depends on it.
- Numerical aperture at the object 0.15.
- Field: image heights up to 10.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -597.3748 | 25.242 | 1.5084 |  |
| 2 | -200.9166 | 0.911 | air |  |
| 3 | 196.2951 | 67.818 | 1.5084 |  |
| 4 | -409.7939 | 0.844 | air |  |
| 5 | 529.6446 | 6.007 | 1.5084 |  |
| 6 | 181.3119 | 14.179 | air |  |
| 7 | -356.9113 | 6.776 | 1.5084 |  |
| 8 | 259.7156 | 29.718 | air |  |
| 9 | -1951.4288 | 11.249 | 1.5084 |  |
| 10 | 224.0588 | 33.845 | air |  |
| 11 | -80.3909 | 11.233 | 1.5084 |  |
| 12 | 559.5923 | 8.464 | air |  |
| 13 | 7435.86 | 38.209 | 1.5084 |  |
| 14 | -154.1071 | 0.867 | air |  |
| 15 | 578.7376 | 41.988 | 1.5084 |  |
| 16 | -221.7634 | 0.86 | air |  |
| 17 | 520.2543 | 27.091 | 1.5084 |  |
| 18 | -580.881 | 0.86 | air |  |
| 19 | 434.8497 | 21.591 | 1.5084 |  |
| 20 | -1469.6787 | 0.86 | air |  |
| 21 | 203.8777 | 23.215 | 1.5084 |  |
| 22 | 822.6243 | 71.754 | air |  |
| 23 | -778.1701 | 8.174 | 1.5084 |  |
| 24 | 100.2296 | 24.584 | air |  |
| 25 | -182.288 | 10.755 | 1.5084 |  |
| 26 | 332.2997 | 53.448 | air |  |
| 27 | -72.2384 | 11.056 | 1.5084 |  |
| 28 | 2288.1473 | 11.5 | air |  |
| 29 | -297.2735 | 22.609 | 1.5084 |  |
| 30 | -139.2217 | 1.289 | air |  |
| 31 | -5373.4418 | 36.531 | 1.5084 |  |
| 32 | -145.1851 | 0.86 | air |  |
| 33 | 638.7734 | 54.278 | 1.5084 |  |
| 34 | -341.527 | 0.86 | air |  |
| 35 | 247.9732 | 26.877 | 1.5084 |  |
| 36 | 1983.1986 | 0.86 | air |  |
| 37 | 160.137 | 28.237 | 1.5084 |  |
| 38 | 339.1395 | 0.862 | air |  |
| 39 | 106.1048 | 70.038 | 1.5084 |  |
| 40 | 73.3426 | 54.566 | air |  |
| 41 | 44.7083 | 16.217 | 1.5084 |  |
| 42 | 95.4941 | 12.459 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12.459 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 31 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 20.0 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
