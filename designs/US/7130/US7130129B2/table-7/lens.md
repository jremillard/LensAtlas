# Relay lens for a lithography mask, 248 nm, table 7

- lens: US7130129B2/table-7
- source: US7130129B2
- example: Table 7, in text.md
- type: lithography, lenses
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 3.5
- numerical_aperture: 0.19
- wavelength_um: 0.24833
- reading: AI

## Description

A lens in the lighting of a wafer scanner. It copies an adjustable frame sharply onto the mask, by
Zeiss, from the patent "Reticle-masking objective with aspherical lenses".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 44.12 from surface 1.
- Stop: surface 11, diameter 217.2.
- Numerical aperture at the object 0.665.
- Field: image heights up to 56.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.28 | 30.35 | 1.508379 |  |
| 2 | -78.14 | 0.9 | air |  |
| 3 | -338.66 | 37.3 | 1.508379 |  |
| 4 | -124.59 | 0.86 | air |  |
| 5 | 2979.91 | 45.5 | 1.508379 |  |
| 6 | -219.18 | 1.65 | air |  |
| 7 | 5302.65 | 40 | 1.508379 |  |
| 8 | -230.16 | 156.3 | air | asphere |
| 9 | -377.28 | 26 | 1.508379 |  |
| 10 | -224.2 | 40.6 | air |  |
| 11 | infinity | 6 | air | stop |
| 12 | 212.83 | 39.7 | 1.508379 | asphere |
| 13 | 1296.09 | 120.3 | air |  |
| 14 | 523.3 | 11.7 | 1.508379 |  |
| 15 | 128.28 | 148.73 | air |  |
| 16 | infinity | 113.55 | air |  |
| 17 | 146.29 | 33.9 | 1.508379 | asphere |
| 18 | 345.28 | 94.3 | air |  |
| 19 | -268.89 | 55 | 1.508379 |  |
| 20 | -200.89 | 0.8 | air |  |
| 21 | 1616.33 | 35.5 | 1.508379 |  |
| 22 | -174.93 | 2.2 | air | asphere |
| 23 | 256.46 | 15.9 | 1.508379 |  |
| 24 | 96.08 | 96.71 | air |  |

The number in the material column is the index at 248.3 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 1.1741 | 3.9084E-08 | 3.863E-13 | 6.5586E-17 | -3.3899E-21 | 1.2432E-25 |
| 12 | 0.2501 | -2.187E-08 | 5.4913E-14 | -7.7358E-17 | 4.1956E-21 | -1.2014E-25 |
| 17 | -0.2356 | -3.4023E-08 | -1.0405E-12 | 7.3414E-17 | -9.7841E-21 | 3.0608E-25 |
| 22 | 0.8321 | 1.435E-07 | -4.9565E-12 | 5.753E-16 | -3.6123E-20 | 1.5494E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 3.5 |  | 0.014 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.19. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 113.3 mm.
- Aspheres: the patent prints EX, which is minus the conic constant.
- Index of the quartz glass at 248.3 nm: the patent prints 1.5084. The more exact usual value
  1.508379 is used.
- With NA 0.19 the path difference on the axis is 11.3 wavelengths. This lens lights the mask and
  is not sharp to one wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
