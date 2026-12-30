# Lithography lens for 248 nm, NA 0.65, example 5

- lens: US6621555B1/example-5
- source: US6621555B1
- example: Numerical example 5, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Canon, from
the patent "Projection optical system and projection exposure apparatus with the same, and device
manufacturing method". 24 lenses, many of them aspheric, so that fewer lenses are needed than usual.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 94.486 from surface 1.
- Stop: not given in the text. Use surface 32. No expected value depends on it.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 337.003 | 22.211 | 1.50850 |  |
| 2 | -355.093 | 0.1 | air |  |
| 3 | 292.157 | 21.149 | 1.50850 | asphere |
| 4 | -560.057 | 0.1 | air | asphere |
| 5 | 521.242 | 20.968 | 1.50850 |  |
| 6 | 76436.568 | 14.385 | air |  |
| 7 | 818.454 | 16.035 | 1.50850 |  |
| 8 | 97.9 | 17.606 | air |  |
| 9 | -1467.092 | 11.428 | 1.50850 | asphere |
| 10 | 142.71 | 26.02 | air | asphere |
| 11 | -212.403 | 11.196 | 1.50850 |  |
| 12 | 353.41 | 20.216 | air |  |
| 13 | -134.21 | 11.24 | 1.50850 |  |
| 14 | -1002.862 | 12.039 | air |  |
| 15 | -236.025 | 15.914 | 1.50850 |  |
| 16 | -156.795 | 0.204 | air |  |
| 17 | 779.273 | 35.407 | 1.50850 |  |
| 18 | -209.072 | 0.1 | air |  |
| 19 | -1786.188 | 23.88 | 1.50850 |  |
| 20 | -273.517 | 0.1 | air | asphere |
| 21 | 826.67 | 19.962 | 1.50850 |  |
| 22 | -782.423 | 9.552 | air |  |
| 23 | 183.291 | 33.305 | 1.50850 |  |
| 24 | 864.185 | 1.121 | air |  |
| 25 | 189.56 | 33.969 | 1.50850 |  |
| 26 | 115.05 | 59.543 | air |  |
| 27 | -247.564 | 11.8 | 1.50850 |  |
| 28 | 180.291 | 32.382 | air |  |
| 29 | -141.987 | 11.8 | 1.50850 |  |
| 30 | 1634.805 | 38.291 | air |  |
| 31 | -432.625 | 19.18 | 1.50850 |  |
| 32 | -225.869 | 43.366 | air |  |
| 33 | -5580.889 | 36.257 | 1.50850 |  |
| 34 | -251.752 | 0.1 | air |  |
| 35 | 656.21 | 28.234 | 1.50850 | asphere |
| 36 | -1123.439 | 11.355 | air |  |
| 37 | 476.442 | 32.359 | 1.50850 |  |
| 38 | -1813.445 | 21.067 | air |  |
| 39 | 285.017 | 37.448 | 1.50850 |  |
| 40 | 3204.814 | 0.415 | air |  |
| 41 | 153.457 | 38.178 | 1.50850 |  |
| 42 | 357.667 | 0.1 | air |  |
| 43 | 144.612 | 27.813 | 1.50850 |  |
| 44 | 279.653 | 12.152 | air |  |
| 45 | 1408.031 | 15.899 | 1.50850 |  |
| 46 | 83.926 | 28.089 | air |  |
| 47 | 98.536 | 31.98 | 1.50850 | asphere |
| 48 | -5814.32 | 39.499 | air |  |

The number in the material column is the index at 248 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.46754 | -8.951376E-09 | -2.28521E-12 | 3.324945E-16 | 2.628948E-20 | 4.673713E-24 | 0 | 0 |
| 4 | 0 | -5.978443E-09 | -1.682938E-12 | 7.47867E-16 | -1.459628E-20 | 4.074521E-24 | 0 | 0 |
| 9 | 0 | -2.123929E-08 | 1.529902E-11 | 2.095313E-15 | -9.109944E-19 | 1.128762E-23 | 0 | 0 |
| 10 | -0.2064869 | -1.153015E-08 | 1.122575E-11 | 1.126785E-15 | -1.300266E-18 | 1.052897E-22 | 0 | 0 |
| 20 | 0 | 2.186523E-09 | 9.742324E-14 | 4.753496E-18 | 6.448689E-23 | 8.837182E-27 | 0 | 0 |
| 35 | 0 | -7.203429E-10 | 3.483951E-15 | -3.090615E-19 | -3.685641E-24 | 1.334447E-29 | 0 | 0 |
| 47 | 0 | 1.133753E-09 | -6.956249E-14 | 3.46624E-16 | -9.83408E-22 | 2.247095E-23 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that both sides are telecentric. With the stop at
  surface 32 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Image distance: not printed. It follows from the printed total length of 1050 mm.
- Field: 27.3 mm is the diameter on the wafer. The height is half of it.
- With NA 0.65 the path difference on the axis is 0.043 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
