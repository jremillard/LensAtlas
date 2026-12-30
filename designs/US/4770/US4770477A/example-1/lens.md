# Lithography lens for 5:1 reduction, NA 0.35, all fused silica, example 1

- lens: US4770477A/example-1
- source: US4770477A
- example: Example 1, in text.md
- type: lithography, lenses
- elements: 11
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
mercury (405 nm), by Perkin-Elmer. All lenses are of fused silica, so it is not corrected for color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 404.7 nm (H line of mercury).
- The patent gives lengths in inches. They were multiplied by 25.4 here.

## System

- Object at a distance of 648.3731 from surface 1.
- Stop: not given in the text. The image side is telecentric.
- Numerical aperture at the object 0.07.
- Field: image heights up to 12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 378.90958 | 15.24 | 1.469617 | fused silica |
| 2 | -533.82418 | 0 | air |  |
| 3 | 156.33954 | 15.24 | 1.469617 | fused silica |
| 4 | 930.81094 | 0 | air |  |
| 5 | 83.71586 | 45.3136 | 1.469617 | fused silica |
| 6 | 46.71822 | 17.78 | air |  |
| 7 | -131.52628 | 7.62 | 1.469617 | fused silica |
| 8 | 262.19658 | 36.03244 | air |  |
| 9 | -54.98338 | 6.14934 | 1.469617 | fused silica |
| 10 | -76.78928 | 2.54 | air |  |
| 11 | 644.81202 | 31.75 | 1.469617 | fused silica |
| 12 | -117.7671 | 0 | air |  |
| 13 | 470.2429 | 50.8 | 1.469617 | fused silica |
| 14 | -305.99634 | 2.54 | air |  |
| 15 | 122.77344 | 31.75 | 1.469617 | fused silica |
| 16 | -357.77932 | 1.27 | air |  |
| 17 | 101.092 | 16.51 | 1.469617 | fused silica |
| 18 | 285.12516 | 23.46706 | air |  |
| 19 | 46.97476 | 6.35 | 1.469617 | fused silica |
| 20 | 36.0426 | 22.987 | air |  |
| 21 | -56.25592 | 3.81 | 1.469617 | fused silica |
| 22 | -116.9543 | 15.24 | air |  |

The number in the material column is the index at 404.7 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | Example 1 |
| image | distance from the last surface to the image |  | 15.24 | mm | 0.1 | printed | Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.35 at the image is printed. The one at the object is this times
  the magnification.
- The patent gives glass names only. The index at 404.7 nm was calculated from the usual formulas of
  fused silica and of Schott LF5.
- The table was read by an AI from the text of the patent and traced before it was taken.
