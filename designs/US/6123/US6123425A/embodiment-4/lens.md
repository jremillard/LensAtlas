# Projection lens whose rear half can be turned for a tilted screen, 4 times

- lens: US6123425A/embodiment-4
- source: US6123425A
- example: Embodiment 4, table 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -4.0022
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Minolta for projectors whose screen can be tilted. The rear half can be turned about the
stop, together with the screen, and the picture stays rectangular. This is the straight state.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 129.7 from surface 1.
- Stop: surface 7.
- Aperture: 20 mm diameter at the stop.
- Field: object heights up to 28.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.622 | 12.702 | 1.765 |  |
| 2 | -207.716 | 0.544 | air |  |
| 3 | 57.486 | 9.073 | 1.765 |  |
| 4 | 137.219 | 4.536 | air |  |
| 5 | -227.078 | 7.349 | 1.511 |  |
| 6 | 33.679 | 43.55 | air |  |
| 7 | infinity | 39.982 | air | stop |
| 8 | -90.695 | 9.796 | 1.756 |  |
| 9 | -82.199 | 6.357 | air |  |
| 10 | -77.101 | 9.596 | 1.756 |  |
| 11 | -469.473 | 4.878 | air |  |
| 12 | -415.372 | 20.991 | 1.756 |  |
| 13 | -107.691 | 1.639 | air |  |
| 14 | 2557.741 | 18.751 | 1.756 |  |
| 15 | -349.002 | 493.839 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface |  | 493.839 | mm | 1 | printed | table 4 |
| distortion | distortion | object height 20 mm | -0.5 | % | 0.03 | printed | table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Distortion: printed as -0.0050, the error of the image height divided by the ideal one, for an
  object height of 20 mm. The table gives the same.
- Materials: the patent prints only the index, no Abbe number and no wavelength.
- The state with the rear half turned by 20 degrees is embodiment 6 at its reference place; see
  embodiment-6.
- Field: the object is 40 x 40 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
