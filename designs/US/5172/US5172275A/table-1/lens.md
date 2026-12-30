# Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.17175 at the film

- lens: US5172275A/table-1
- source: US5172275A
- example: Table 1, in text.md
- type: relay
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.7278
- numerical_aperture: 0.125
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
- Stop: surface 13.
- Numerical aperture at the object 0.125.
- Field: object heights up to 14.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 34 | 1.5168 / 64.17 | BK7 |
| 2 | infinity | 49.56 | air |  |
| 3 | infinity | 6 | 1.5168 / 64.17 | BK7 |
| 4 | infinity | 1 | air |  |
| 5 | 65.1231 | 9.11 | 1.58599 / 61.04 | LGSK2 |
| 6 | -153.032 | 0.9 | air |  |
| 7 | 51.9944 | 10.43 | 1.58599 / 61.04 | LGSK2 |
| 8 | -67.5236 | 4.05 | 1.6134 / 44.3 | KZFSN4 |
| 9 | 126.886 | 0.9 | air |  |
| 10 | 29.9767 | 8.47 | 1.48656 / 84.47 | FK51 |
| 11 | -161.923 | 6.71 | 1.68248 / 48.2 | LAF20 |
| 12 | 17.041 | 5.91 | air |  |
| 13 | infinity | 5.91 | air | stop |
| 14 | -18.9197 | 3 | 1.6134 / 44.3 | KZFSN4 |
| 15 | 45.7245 | 9.07 | 1.58599 / 61.04 | LGSK2 |
| 16 | -28.3964 | 0.94 | air |  |
| 17 | -78.6332 | 4 | 1.6134 / 44.3 | KZFSN4 |
| 18 | 30.3167 | 14.88 | 1.58599 / 61.04 | LGSK2 |
| 19 | -62.5651 | 0.98 | air |  |
| 20 | 71.93 | 11.72 | 1.58599 / 61.04 | LGSK2 |
| 21 | -56.759 | 19.04 | air |  |
| 22 | 77.1517 | 18.55 | 1.54739 / 53.63 | BALF5 |
| 23 | -26.8715 | 16.87 | 1.72 / 50.41 | LAK10 |
| 24 | 82.2018 | 5 | air |  |
| 25 | infinity | 8 | 1.5168 / 64.17 | BK7 |
| 26 | infinity | 15 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -0.7278 |  | 0.004 | printed | 1/1.374, in the text |
| bf | image distance |  | 15 | mm | 0.25 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the glasses with a six-digit code (index and Abbe number with three digits). The
  more exact indexes are those of the glass catalogs for the named glasses.
- The object height is half of the 28.8 mm sensor row; the film line is 20.96 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
