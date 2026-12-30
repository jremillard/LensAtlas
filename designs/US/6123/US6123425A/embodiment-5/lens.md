# Projection lens with a turnable afocal rear part, 21 times

- lens: US6123425A/embodiment-5
- source: US6123425A
- example: Embodiment 5, table 7, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -21.39
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Minolta for projectors whose screen can be tilted. Its rear part is a weak telescope of
three lenses. When it is turned, the picture turns with it and stays rectangular. This is the
straight state.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 60.7 from surface 1.
- Stop: surface 7.
- Aperture: 14 mm diameter at the stop.
- Field: object heights up to 14.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.045 | 9.5 | 1.7 |  |
| 2 | 118.267 | 8 | air |  |
| 3 | -46.391 | 2.78 | 1.578 |  |
| 4 | 40.574 | 3 | air |  |
| 5 | 124.23 | 6.63 | 1.708 |  |
| 6 | -46.972 | 9.54 | air |  |
| 7 | infinity | 19.4 | air | stop |
| 8 | 148.242 | 19.89 | 1.708 |  |
| 9 | -307.921 | 12 | air |  |
| 10 | -120.049 | 8.34 | 1.578 |  |
| 11 | 161.098 | 24 | air |  |
| 12 | -423.472 | 28.5 | 1.7 |  |
| 13 | -109.096 | 18.42 | air |  |
| 14 | 2487.853 | 10 | 1.7 |  |
| 15 | 254.693 | 25 | air |  |
| 16 | -225.611 | 5 | 1.7 |  |
| 17 | 1357.448 | 60 | air |  |
| 18 | -1615.694 | 60 | 1.7 |  |
| 19 | -171.56 | 3304.56 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface |  | 3304.56 | mm | 90 | printed | table 7 |
| distortion | distortion | object height 10 mm | -0.09 | % | 0.03 | printed | table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Distortion: printed as -0.0009, the error of the image height divided by the ideal one, for an
  object height of 10 mm. The table gives the same.
- Distance in front of the rear part: the table has X = 20 for its pivot and 150 mm from there to
  surface 14. Together they make 170 mm from surface 1. With this the light is sharp on the screen.
- Materials: the patent prints only the index, no Abbe number and no wavelength.
- The state with the rear part turned by 10 degrees did not trace to the printed place and is left
  out.
- Field: the object is 20 x 20 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
