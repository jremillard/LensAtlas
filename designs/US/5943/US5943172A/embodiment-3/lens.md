# Lithography lens for 248 nm, NA 0.61

- lens: US5943172A/embodiment-3
- source: US5943172A
- example: Third embodiment, in text.md
- type: lithography, lenses
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.61
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Groups of lenses with positive
and negative power take turns to make the image flat. All lenses are of fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 121.885 from surface 1.
- Stop: not given in the text. Use surface 28. No expected value depends on it.
- Numerical aperture at the object 0.1525.
- Field: image heights up to 12.1.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -478.111 | 27.441 | 1.5084 |  |
| 2 | -191.4998 | 2.232 | air |  |
| 3 | 212.2182 | 32.015 | 1.5084 |  |
| 4 | -382.9994 | 11.344 | air |  |
| 5 | 406.196 | 22.868 | 1.5084 |  |
| 6 | 129.7545 | 23.269 | air |  |
| 7 | -235.6398 | 7.011 | 1.5084 |  |
| 8 | 197.8461 | 41.41 | air |  |
| 9 | -81.2372 | 11.942 | 1.5084 |  |
| 10 | 615.9498 | 13.302 | air |  |
| 11 | 9231.9646 | 35.235 | 1.5084 |  |
| 12 | -165.4815 | 0.921 | air |  |
| 13 | 777.2557 | 41.162 | 1.5084 |  |
| 14 | -227.4999 | 0.915 | air |  |
| 15 | 699.0862 | 27.441 | 1.5084 |  |
| 16 | -520.648 | 0.915 | air |  |
| 17 | 505.6712 | 27.441 | 1.5084 |  |
| 18 | -1297.3977 | 0.915 | air |  |
| 19 | 208.7835 | 27.891 | 1.5084 |  |
| 20 | 870.4941 | 58.687 | air |  |
| 21 | -3688.2261 | 8.69 | 1.5084 |  |
| 22 | 108.6197 | 39.842 | air |  |
| 23 | -196.0262 | 11.434 | 1.5084 |  |
| 24 | 340.9139 | 52.565 | air |  |
| 25 | -76.8355 | 11.754 | 1.5084 |  |
| 26 | 4588.2284 | 12.013 | air |  |
| 27 | -293.0536 | 22.868 | 1.5084 |  |
| 28 | -145.6555 | 1.371 | air |  |
| 29 | -3193.57 | 41.162 | 1.5084 |  |
| 30 | -152.0488 | 0.915 | air |  |
| 31 | 713.1951 | 32.929 | 1.5084 |  |
| 32 | -351.8 | 0.915 | air |  |
| 33 | 266.2131 | 32.762 | 1.5084 |  |
| 34 | 2271.3875 | 0.915 | air |  |
| 35 | 170.4888 | 28.969 | 1.5084 |  |
| 36 | 359.6486 | 0.916 | air |  |
| 37 | 111.2772 | 76.146 | 1.5084 |  |
| 38 | 78.0854 | 56.666 | air |  |
| 39 | 48.5057 | 16.986 | 1.5084 |  |
| 40 | 100.4989 | 13.9424 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.61 |  | 0.0061 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 28 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the numerical aperture 0.61 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 24.2 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
