# Lithography lens for 5:1 reduction, NA 0.35, two glasses, example 2

- lens: US4770477A/example-2
- source: US4770477A
- example: Example 2, in text.md
- type: lithography, lenses
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.35
- wavelength_um: 0.40466
- reading: AI

## Description

A lens that copies the pattern of a mask five times smaller onto a wafer, with the violet line of
mercury (405 nm), by Perkin-Elmer. Lenses of flint glass between those of fused silica correct the
color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 404.7 nm (H line of mercury).
- The patent gives lengths in inches. They were multiplied by 25.4 here.

## System

- Object at a distance of 606.10242 from surface 1.
- Stop: not given in the text. The image side is telecentric.
- Numerical aperture at the object 0.07.
- Field: image heights up to 12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2379.7768 | 15.24 | 1.469617 | fused silica |
| 2 | -302.06696 | 0 | air |  |
| 3 | 296.89552 | 15.24 | 1.469617 | fused silica |
| 4 | -1254.16564 | 2.54 | air |  |
| 5 | 122.38228 | 17.78 | 1.469617 | fused silica |
| 6 | 330.49718 | 3.16992 | air |  |
| 7 | 65.83934 | 21.41474 | 1.469617 | fused silica |
| 8 | 47.92218 | 18.69186 | air |  |
| 9 | -179.12334 | 7.62 | 1.606678 | Schott LF5 |
| 10 | 90.87866 | 49.05502 | air |  |
| 11 | -54.49316 | 7.62 | 1.469617 | fused silica |
| 12 | -65.00876 | 2.54 | air |  |
| 13 | 616.02366 | 31.75 | 1.469617 | fused silica |
| 14 | -114.56162 | 2.54 | air |  |
| 15 | 174.21098 | 40.64 | 1.469617 | fused silica |
| 16 | -131.09702 | 1.78308 | air |  |
| 17 | -128.88976 | 5.08 | 1.606678 | Schott LF5 |
| 18 | 107.27944 | 2.54 | air |  |
| 19 | 114.92484 | 35.56 | 1.469617 | fused silica |
| 20 | -188.29782 | 2.54 | air |  |
| 21 | 97.88652 | 31.75 | 1.469617 | fused silica |
| 22 | -350.18472 | 4.79552 | air |  |
| 23 | 80.86344 | 13.39088 | 1.469617 | fused silica |
| 24 | 110.78972 | 10.46988 | air |  |
| 25 | 58.82894 | 6.35 | 1.469617 | fused silica |
| 26 | 42.2529 | 30.58414 | air |  |
| 27 | -57.85866 | 3.81 | 1.606678 | Schott LF5 |
| 28 | -117.78742 | 15.2527 | air |  |

The number in the material column is the index at 404.7 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | Example 2 |
| image | distance from the last surface to the image |  | 15.2527 | mm | 0.1 | printed | Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.35 at the image is printed. The one at the object is this times
  the magnification.
- The patent gives glass names only. The index at 404.7 nm was calculated from the usual formulas of
  fused silica and of Schott LF5.
- The glass column of the patent repeats the glass name in the rows of the air spaces. Those rows
  are air.
- The table was read by an AI from the text of the patent and traced before it was taken.
