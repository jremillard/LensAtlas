# Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.1374 at the film

- lens: US5172275A/table-2
- source: US5172275A
- example: Table 2, in text.md
- type: relay
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.7278
- numerical_aperture: 0.1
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
- Stop: surface 16.
- Numerical aperture at the object 0.1.
- Field: object heights up to 14.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 29.05 | 1.5168 / 64.17 | BK7 |
| 2 | infinity | 48.58 | air |  |
| 3 | infinity | 4 | 1.5168 / 64.17 | BK7 |
| 4 | infinity | 6 | air |  |
| 5 | -37.5865 | 5 | 1.65412 / 39.63 | KZFSN5 |
| 6 | 80.1994 | 9.88 | 1.50137 / 56.41 | K10 |
| 7 | -51.1244 | 1 | air |  |
| 8 | 103.021 | 8.7 | 1.58599 / 61.04 | LGSK2 |
| 9 | -76.5635 | 1.33 | air |  |
| 10 | 56.9611 | 10.05 | 1.58599 / 61.04 | LGSK2 |
| 11 | 117.738 | 1 | air |  |
| 12 | 47.9976 | 7.83 | 1.48656 / 84.47 | FK51 |
| 13 | -77.408 | 1.43 | air |  |
| 14 | -72.1304 | 9.87 | 1.55836 / 54.16 | KZFSN2 |
| 15 | 28.3067 | 2.86 | air |  |
| 16 | infinity | 2.86 | air | stop |
| 17 | -28.3067 | 9.87 | 1.55836 / 54.16 | KZFSN2 |
| 18 | 72.1304 | 1.43 | air |  |
| 19 | 77.408 | 7.83 | 1.48656 / 84.47 | FK51 |
| 20 | -47.9976 | 1 | air |  |
| 21 | -148.567 | 5.56 | 1.58599 / 61.04 | LGSK2 |
| 22 | -59.4914 | 1.11 | air |  |
| 23 | 71.015 | 12.71 | 1.58599 / 61.04 | LGSK2 |
| 24 | -111.36 | 7.5 | air |  |
| 25 | 43.2192 | 10 | 1.50137 / 56.41 | K10 |
| 26 | -66.2266 | 9.16 | 1.65412 / 39.63 | KZFSN5 |
| 27 | 31.7598 | 6 | air |  |
| 28 | infinity | 4 | 1.5168 / 64.17 | BK7 |
| 29 | infinity | 44.4 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -0.7278 |  | 0.004 | printed | 1/1.374, in the text |
| bf | image distance |  | 44.4 | mm | 0.25 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the glasses with a six-digit code (index and Abbe number with three digits). The
  more exact indexes are those of the glass catalogs for the named glasses.
- The object height is half of the 28.8 mm sensor row; the film line is 20.96 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
