# Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.14935 at the film

- lens: US5172275A/table-4
- source: US5172275A
- example: Table 4, in text.md
- type: relay
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.7278
- numerical_aperture: 0.1087
- object_field_mm: 14.4
- wavelength_um: 0.5876
- reading: AI

## Description

A relay for a machine that turns movie films into high-definition television. It is a double Gauss
lens with extra lenses at both ends and images a line of the film on a row of sensors. Special
glasses bring all colors from blue to red to one focus. The plane plates are windows and prisms of
the machine. The design runs backward: the sensor is the object and the film the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the d line.

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 17.
- Numerical aperture at the object 0.1087.
- Field: object heights up to 14.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 29.05 | 1.5168 / 64.17 | BK7 |
| 2 | infinity | 32.83 | air |  |
| 3 | infinity | 4 | 1.5168 / 64.17 | BK7 |
| 4 | infinity | 6 | air |  |
| 5 | -60.5627 | 15 | 1.88067 / 41.01 | LASFN31 |
| 6 | 115.8846 | 1 | air |  |
| 7 | 107.9397 | 10.96 | 1.58599 / 61.04 | LGSK2 |
| 8 | -65.7726 | 1 | air |  |
| 9 | 138.931 | 12.32 | 1.58599 / 61.04 | LGSK2 |
| 10 | -138.931 | 1 | air |  |
| 11 | 73.2334 | 6.92 | 1.58599 / 61.04 | LGSK2 |
| 12 | 311.9358 | 5.55 | air |  |
| 13 | 35.4585 | 10.09 | 1.48656 / 84.47 | FK51 |
| 14 | -94.9292 | 1.01 | air |  |
| 15 | -90.9826 | 5.62 | 1.55836 / 54.16 | KZFSN2 |
| 16 | 26.5409 | 4.61 | air |  |
| 17 | infinity | 4.4 | air | stop |
| 18 | -28.514 | 7.96 | 1.55836 / 54.16 | KZFSN2 |
| 19 | 82.3597 | 1.5 | air |  |
| 20 | 90.7535 | 10.05 | 1.48656 / 84.47 | FK51 |
| 21 | -38.2278 | 5.06 | air |  |
| 22 | 875.9562 | 7.18 | 1.58599 / 61.04 | LGSK2 |
| 23 | -87.3401 | 1 | air |  |
| 24 | 74.7287 | 8.07 | 1.58599 / 61.04 | LGSK2 |
| 25 | -268.6047 | 1 | air |  |
| 26 | 41.0706 | 9.59 | 1.58599 / 61.04 | LGSK2 |
| 27 | -203.6064 | 1 | air |  |
| 28 | -256.9018 | 11.36 | 1.88067 / 41.01 | LASFN31 |
| 29 | 29.0914 | 6 | air |  |
| 30 | infinity | 4 | 1.5168 / 64.17 | BK7 |
| 31 | infinity | 44.884 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -0.7278 |  | 0.004 | printed | 1/1.374, in the text |
| bf | image distance |  | 44.884 | mm | 0.25 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the glasses with a six-digit code (index and Abbe number with three digits). The
  more exact indexes are those of the glass catalogs for the named glasses.
- The object height is half of the 28.8 mm sensor row; the film line is 20.96 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
