# Telecentric rear converter 2x for a video lens f/1.6

- lens: US4588265A/embodiment-9
- source: US4588265A
- example: embodiment 9, in text.md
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

- Object at a distance of -18.87687 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3125.
- Field: object heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 1 | 1.796 / 45.52 |  |
| 2 | 9.212 | 1.5 | air |  |
| 3 | 10.197 | 3.5 | 1.575 / 41.55 |  |
| 4 | -19.107 | 1 | air |  |
| 5 | -15.388 | 1 | 1.713 / 53.97 |  |
| 6 | 10.392 | 12.24 | air |  |
| 7 | -213.644 | 6 | 1.516 / 64.12 |  |
| 8 | -9.485 | 2 | 1.805 / 25.36 |  |
| 9 | -12.352 | 20.7713 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 2 |  | 0.02 | printed | embodiment 9 in text.md |
| bf | paraxial image from the last surface of the table |  | 20.78815 | mm | 0.085 | printed | embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image that the video lens makes. It lies behind the first surface of the
  converter, so its distance has a minus sign.
- The numerical aperture at the object belongs to the f-number of 1.6 of the video lens (1 divided
  by twice 1.6).
- The table was read by an AI from the text of the patent and traced before it was taken.
