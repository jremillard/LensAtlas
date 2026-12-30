# Lithography lens with magnification 3, NA 0.3 at the wafer

- lens: US6885908B2/table-1
- source: US6885908B2
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 3.0
- numerical_aperture: 0.1
- wavelength_um: 0.248
- reading: AI

## Description

A projection lens that a computer program found by itself with a genetic algorithm, by Nikon, from
the patent "Method of determining movement sequence, alignment apparatus, method and apparatus of
designing optical system, and medium in which program realizing the designing method". The table
starts at the wafer, so the lens magnifies three times here. In a stepper the light goes the other
way.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the printed index. The patent does not say for what wavelength.

## System

- Object at a distance of 12.49751 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.3.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -120.85562 | 18.23479 | 1.563840 |  |
| 2 | -70.82037 | 12.6789 | air |  |
| 3 | -92.19251 | 7.16914 | 1.563840 |  |
| 4 | -59.21449 | 17.55595 | air |  |
| 5 | -2708.9951 | 18.44782 | 1.563840 |  |
| 6 | -132.78761 | 6.51286 | air |  |
| 7 | infinity | 8.63269 | air | stop |
| 8 | 173.72702 | 17.51225 | 1.563840 |  |
| 9 | -238.22683 | 12.06856 | air |  |
| 10 | -101.43114 | 17.1104 | 1.563840 |  |
| 11 | -203.60368 | 15.33085 | air |  |
| 12 | 166.15887 | 5.69882 | 1.563840 |  |
| 13 | -238.28227 | 3.88554 | air |  |
| 14 | -81.50201 | 6.11086 | 1.563840 |  |
| 15 | -78.07944 | 6.05381 | air |  |
| 16 | 74.48074 | 12.50264 | 1.563840 |  |
| 17 | -220.48073 | 11.91135 | air |  |
| 18 | -82.31072 | 8.0805 | 1.563840 |  |
| 19 | 275.42052 | 19.38991 | air |  |
| 20 | -67.68594 | 9.24998 | 1.563840 |  |
| 21 | -210.48779 | 7.57457 | air |  |
| 22 | -244.62903 | 15.02358 | 1.563840 |  |
| 23 | -48.4436 | 9.91096 | air |  |
| 24 | 69.69555 | 8.01551 | 1.563840 |  |
| 25 | 97.21932 | 10.30374 | air |  |
| 26 | -28.90898 | 14.32626 | 1.563840 |  |
| 27 | 102.56872 | 7.92284 | air |  |
| 28 | 43.32668 | 8.2293 | 1.563840 |  |
| 29 | 2828.72964 | 10.81079 | air |  |
| 30 | 243.23452 | 16.81079 | 1.563840 |  |
| 31 | 39.78134 | 24.96409 | air |  |

The number in the material column is the printed index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 3 |  | 0.012 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.1. The one at the object is
  calculated with the magnification.
- Aperture: NA 0.30 is printed for the reduced side, the wafer. That is the object of the table. At
  the other end it is 0.1.
- Wavelength: not given. 248 nm is taken for the comparison only; the index is the printed one.
- With NA 0.1 the path difference on the axis is 0.39 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
