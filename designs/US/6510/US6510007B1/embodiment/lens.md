# Collecting lens for a flow cytometer, NA 1.2, about 11 times

- lens: US6510007B1/embodiment
- source: US6510007B1
- example: Table in text.md
- type: inspection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 11.0
- numerical_aperture: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Becton Dickinson that collects light from cells which flow through a flat glass channel
with water. The first lens is joined to the wall of the channel with an optical gel. It makes a
picture about 11 times larger, 127 mm behind the lens. Only two common kinds of glass are used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.0889 from surface 1, in a medium 1.333.
- Stop: surface 5.
- Numerical aperture at the object 1.2.
- Field: object heights up to 0.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.94 | 1.45857/67.7 | wall of the flow cell |
| 2 | infinity | 0.1682 | 1.4655 | optical gel |
| 3 | infinity | 0.8 | 1.51680/64.17 |  |
| 4 | infinity | 3.915 | 1.51680/64.17 |  |
| 5 | -4.66 | 1.5 | air | stop |
| 6 | -16.918 | 5 | 1.51680/64.17 |  |
| 7 | -10.894 | 1 | air |  |
| 8 | -26.836 | 5 | 1.51680/64.17 |  |
| 9 | -15.008 | 1 | air |  |
| 10 | -103.704 | 9 | 1.51680/64.17 |  |
| 11 | -14.012 | 3 | 1.68893/31.18 |  |
| 12 | -34.38 | 2 | air |  |
| 13 | 123.446 | 3 | 1.68893/31.18 |  |
| 14 | 34.38 | 12 | 1.51680/64.17 |  |
| 15 | -36.554 | 126.731 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 11 |  | 0.5 | printed | text: preferably 10.5 to 11.5 |
| bf | distance from the last surface to the image | best focus of the full aperture | 126.731 | mm | 3.6 | printed | table, text |

## Printed but not compared

- Spot size below 0.1 mm at the image and the wavelength range from 0.4 to 0.7 micrometers.

## Notes

- Surfaces 1 to 4 are flat. In the text the sign for infinity was read as the number 4.
- Index of water: 1.333, not printed.
- Index of the gel at 587.6 nm: 1.4655, between the printed 1.467 at 550 nm and 1.459 at 700 nm.
- Image distance: rays from the axis cross it 127 to 130 mm behind the lens, the outer ones nearest.
  The printed 126.731 mm is a best focus, so the tolerance is 3.6 mm.
- The surfaces are listed from the specimen, as in the patent. The light goes this way too.
- The table was read by an AI from the text of the patent and traced before it was taken.
