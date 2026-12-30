# Projection system with a curved mirror, 15 lenses, f/1.97

- lens: US11754916B2/example-1
- source: US11754916B2
- example: Example 1, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.97
- numerical_aperture: 0.2541
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector that have a shorter projection distance". 15 lenses make a real
image of the display inside. A curved mirror behind them enlarges it on the screen, about 157 times.
7 surfaces are aspheric. All faces share one axis; only one half of the field is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.5 from surface 1.
- Stop: surface 15.
- Aperture: 15 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.95 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 5 | air |  |
| 3 | sphere | 29.33178 | 10.078656 | 1.442044 / 86.63 |  |
| 4 | sphere | -46.7571 | 0.1 | air |  |
| 5 | sphere | 148.79233 | 7.071831 | 1.772054 / 47.71 |  |
| 6 | sphere | -26.54503 | 6.108227 | 2.0196 / 20.783 |  |
| 7 | sphere | -95.30317 | 0.1 | air |  |
| 8 | sphere | 57.12601 | 5.870101 | 1.494958 / 52.92 |  |
| 9 | sphere | -24.31043 | 1 | 2.0508 / 26.942 |  |
| 10 | sphere | -887.31514 | 0.2 | air |  |
| 11 | sphere | 37.22942 | 2.436591 | 1.986125 / 16.48 |  |
| 12 | sphere | 155.01669 | 2.483493 | air |  |
| 13 | sphere | -45.82387 | 8.6095 | 1.526239 / 38.78 |  |
| 14 | sphere | -32.53128 | 9.5 | air |  |
| 15 | sphere | infinity | 0.1 | air | stop |
| 16 | sphere | -323.72495 | 2 | 2.0508 / 26.942 |  |
| 17 | sphere | 42.89214 | 1.15812 | air |  |
| 18 | sphere | 1757.31503 | 4.943349 | 1.840029 / 18.61 |  |
| 19 | sphere | -12.35292 | 2 | 2.0508 / 26.942 |  |
| 20 | sphere | -48.32828 | 28.476179 | air |  |
| 21 | sphere | 45.45967 | 15 | 1.686174 / 23.14 |  |
| 22 | sphere | -29.191 | 12.671948 | 1.990031 / 16.9 |  |
| 23 | sphere | -3485.13836 | 4.481986 | air |  |
| 24 | even asphere | 105.64407 | 6 | 1.531131 / 55.75 |  |
| 25 | even asphere | -519.77235 | 24.526951 | air |  |
| 26 | even asphere | -78.70625 | 6 | 1.531131 / 55.75 |  |
| 27 | even asphere | 66.20602 | 2.620232 | air |  |
| 28 | even asphere | 57.65154 | 65 | 1.509398 / 56.47 |  |
| 29 | even asphere | -17.73917 | -40 | mirror |  |
| 30 | even asphere | 60 | -286 | air |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | 5.747129 | -1.773701E-05 | 2.099464E-08 | -5.487779E-11 | 7.584515E-15 |
| 25 | -100 | -1.423867E-05 | 1.409802E-08 | -4.012394E-11 | 8.047043E-15 |
| 26 | 5.86971 | -6.931921E-06 | -2.037596E-08 | 2.860225E-11 | -4.032263E-15 |
| 27 | 0.5341384 | -3.273916E-05 | 1.751897E-08 | -7.121867E-12 | 1.654097E-15 |
| 28 | 1.933343 | 3.63149E-06 | -9.290606E-09 | 1.233337E-11 | -7.387416E-15 |
| 29 | -3.045767 | -1.087866E-05 | 3.933264E-08 | -6.851884E-11 | 6.380783E-14 |
| 30 | 1.393652 | -1.213214E-06 | 3.767339E-09 | -2.904918E-12 | 9.240926E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height | height on the screen | ray from the edge of the display | 1897.748 | mm | 10 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- A flat mirror folds the light. It is left out here: the path is drawn straight, with the same
  distances, and all signs behind it are turned.
- Examples 2 to 6 of the patent have the same lenses. They differ only in where flat mirrors fold
  the light, so they are the same lens here.
- The focal length is not printed. The table gives -1.976 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
