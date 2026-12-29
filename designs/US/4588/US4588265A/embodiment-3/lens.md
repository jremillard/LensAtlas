# Telecentric rear converter 2x for a video lens f/1.6

- lens: US4588265A/embodiment-3
- source: US4588265A
- example: embodiment 3, in text.md
- type: converter lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 2.0
- numerical_aperture: 0.3125
- wavelength_um: 0.5876
- reading: AI

## Description

A converter that sits between a video lens and the camera and makes the focal length longer, 2
times. It keeps the main rays parallel to the axis, so a color prism in the camera works as before.
By Nikon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -19.94969 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3125.
- Field: object heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 1 | 1.713 / 53.97 |  |
| 2 | 10.351 | 1.5 | air |  |
| 3 | 10.799 | 3.5 | 1.575 / 41.55 |  |
| 4 | -23.172 | 1 | air |  |
| 5 | -17.582 | 1 | 1.713 / 53.97 |  |
| 6 | 8.652 | 13.276 | air |  |
| 7 | 84.73 | 1 | 1.805 / 25.36 |  |
| 8 | 29.71 | 1 | air |  |
| 9 | 67.132 | 5 | 1.516 / 64.12 |  |
| 10 | -12.057 | 20.76111 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 2 |  | 0.02 | printed | embodiment 3 in text.md |
| bf | paraxial image from the last surface of the table |  | 20.72529 | mm | 0.085 | printed | embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image that the video lens makes. It lies behind the first surface of the
  converter, so its distance has a minus sign.
- The numerical aperture at the object belongs to the f-number of 1.6 of the video lens (1 divided
  by twice 1.6).
- The table was read by an AI from the text of the patent and traced before it was taken.
