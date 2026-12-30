# Zoom part with a virtual image for a lens array, f = -14 to -40 mm

- lens: US4571032A/embodiment-2
- source: US4571032A
- example: Second embodiment, FIG. 7, the zoom part
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: -14 to -40
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon that makes a virtual picture. Behind it an array of gradient rods carries this
picture to the film or sensor, so the camera can be very short. The light of each picture point
leaves nearly parallel to the axis, as the array needs it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: virtual, in front of the last surface. See the column image distance and the notes.

| position | focal length | S_1 | S_2 | image distance |
|---|---|---|---|---|
| 1 | -14 | 1.436 | 16 | -23.71 |
| 2 | -28 | 11.475 | 8.863 | -23.71 |
| 3 | -40 | 14.487 | 2.745 | -23.71 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.031 | 2 | 1.80518 / 25.4 |  |
| 2 | 37.259 | 7.52 | 1.58913 / 61.0 |  |
| 3 | -76.41 | 0.12 | air |  |
| 4 | 25.085 | 4.51 | 1.62299 / 58.2 |  |
| 5 | 67.808 | S_1 | air |  |
| 6 | -953.365 | 0.9 | 1.58913 / 61.0 |  |
| 7 | 11.473 | 3.24 | air |  |
| 8 | -19.418 | 0.72 | 1.58913 / 61.0 |  |
| 9 | 14.172 | 2.69 | 1.80518 / 25.4 |  |
| 10 | 72.777 | S_2 | air |  |
| 11 | -29.991 | 1 | 1.51633 / 64.1 |  |
| 12 | 1318.117 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -14 | mm | 0.056 | printed | head of the table of spacings |
| f_2 | focal length | position 2 | -28 | mm | 0.112 | printed | head of the table of spacings |
| f_3 | focal length | position 3 | -40 | mm | 0.16 | printed | head of the table of spacings |
| image_1 | image distance behind the last surface | position 1 | -23.71 | mm | 0.01 | printed | l_0 = 25.0 and d_12 = 1.29 |
| image_2 | image distance behind the last surface | position 2 | -23.71 | mm | 0.01 | printed | l_0 = 25.0 and d_12 = 1.29 |
| image_3 | image distance behind the last surface | position 3 | -23.71 | mm | 0.01 | printed | l_0 = 25.0 and d_12 = 1.29 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table goes on with an array of rod lenses with a gradient (SLA): it starts 1.29 behind the
  last surface, each rod has a diameter of 1.05 mm, the axis index 1.538, the gradient constant a =
  0.0161 and the length 27.946. The array makes an upright picture with the magnification 1 from 25
  mm in front of it to 25 mm behind it. It is no lens with one axis, so the table here ends at the
  zoom part.
- The image distance is negative: the picture is virtual and lies in front of the last surface, 25
  mm in front of the array. The last thickness is this distance, printed as l_0 = 25.0 minus 1.29.
  The trace gives it within 0.002 mm at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
