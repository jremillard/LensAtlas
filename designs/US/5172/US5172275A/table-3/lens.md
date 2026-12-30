# Relay for a film scanner, sharp for all colors, 1 to 0.728, NA 0.14935 at the film

- lens: US5172275A/table-3
- source: US5172275A
- example: Table 3, in text.md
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
- Stop: surface 15.
- Numerical aperture at the object 0.1087.
- Field: object heights up to 14.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 29.05 | 1.5168 / 64.17 | BK7 |
| 2 | infinity | 45.92 | air |  |
| 3 | infinity | 4 | 1.5168 / 64.17 | BK7 |
| 4 | infinity | 6 | air |  |
| 5 | -42.221 | 9.93 | 1.788 / 47.38 | LASF014 |
| 6 | 59.9993 | 11.11 | 1.58599 / 61.04 | LGSK2 |
| 7 | -58.3798 | 0.5 | air |  |
| 8 | 62.1033 | 10.2 | 1.58599 / 61.04 | LGSK2 |
| 9 | -79.8413 | 0.53 | air |  |
| 10 | 73.2211 | 5.4 | 1.58599 / 61.04 | LGSK2 |
| 11 | 141.494 | 0.5 | air |  |
| 12 | 31.2365 | 9.98 | 1.48656 / 84.47 | FK51 |
| 13 | -137.29 | 6.33 | 1.734 / 51.47 | LAK09 |
| 14 | 25.2015 | 5.16 | air |  |
| 15 | infinity | 5.16 | air | stop |
| 16 | -25.2015 | 6.33 | 1.734 / 51.47 | LAK09 |
| 17 | 137.29 | 9.98 | 1.48656 / 84.47 | FK51 |
| 18 | -31.2365 | 0.5 | air |  |
| 19 | -1117 | 5.73 | 1.58599 / 61.04 | LGSK2 |
| 20 | -92.1109 | 0.5 | air |  |
| 21 | 58.8936 | 9.64 | 1.58599 / 61.04 | LGSK2 |
| 22 | -79.8413 | 4.85 | air |  |
| 23 | 50.6343 | 10.71 | 1.58599 / 61.04 | LGSK2 |
| 24 | -48.0574 | 15 | 1.788 / 47.38 | LASF014 |
| 25 | 32.2625 | 6 | air |  |
| 26 | infinity | 4 | 1.5168 / 64.17 | BK7 |
| 27 | infinity | 46.98 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -0.7278 |  | 0.004 | printed | 1/1.374, in the text |
| bf | image distance |  | 46.98 | mm | 0.25 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the glasses with a six-digit code (index and Abbe number with three digits). The
  more exact indexes are those of the glass catalogs for the named glasses.
- The object height is half of the 28.8 mm sensor row; the film line is 20.96 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
