# Projection lens, 8 elements, 66.85 mm

- lens: US5812326A/table-5
- source: US5812326A
- example: Table 5, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 66.85
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens". It has 8
elements and 5 aspheric surfaces. The focal length is 66.85 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 612.865 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image: the last surface. It is the picture panel, behind its cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 914.26 | 8.5 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 1225.54 | 9.68 | air | asphere |
| 3 | 15824.5 | 6.1 | 1.65844 / 50.9 | element 2 |
| 4 | 44.083 | 35.07 | air |  |
| 5 | 74.73 | 14.73 | 1.62004 / 36.3 | element 3 |
| 6 | -168.76 | 32.56 | air |  |
| 7 | -57.497 | 5 | 1.49018 / 57.8 | element 4, asphere |
| 8 | -56.828 | 0.4 | air | asphere |
| 9 | -73.435 | 5.02 | 1.80518 / 25.5 | element 5 |
| 10 | 154.37 | 18.28 | 1.51633 / 64.1 | element 6 |
| 11 | -56.244 | 0.3 | air |  |
| 12 | -381.68 | 16.98 | 1.62041 / 60.3 | element 7 |
| 13 | -61.632 | 109.78 | air |  |
| 14 | infinity | 2 | 1.49018 / 57.8 | element 8 |
| 15 | -84.14 | 8 | air | asphere, Fresnel surface |
| 16 | infinity | 3 | 1.51633 / 64.1 |  |
| 17 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.8658E-06 | -1.3093E-10 | 2.3823E-14 | 5.0168E-18 |
| 2 | 0 | 1.7307E-06 | -1.2268E-10 | -2.2713E-14 | -5.5619E-18 |
| 7 | 0 | -3.9016E-08 | -1.0447E-10 | 4.4163E-14 | 2.6554E-18 |
| 8 | 0 | 3.1159E-06 | 3.3139E-10 | 6.7965E-14 | 4.9343E-18 |
| 15 | -5.61147 | 2.0853E-08 | 9.0546E-11 | -3.7248E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 66.85 | mm | 0.267 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is the Fresnel lens of the patent (its lens L6), which this file did not say before:
  light meets it at its vertex plane and is bent as if the surface had the slope of the curve at
  that height. The curve is given by the radius and the aspheric terms.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated, so that the image of the screen falls on the last surface, where the
  text has the picture panel. The magnification is then -0.0995 (screen 10 times larger).
- Other setting: for another size of the picture the patent prints 34.02 behind surface 6 and 107.92
  behind surface 13. The screen is then at about 829 (calculated), 13.4 times larger than the panel.
