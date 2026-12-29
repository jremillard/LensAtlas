# Telecentric rear converter 1.4x for a video lens f/1.6

- lens: US4588265A/embodiment-4
- source: US4588265A
- example: embodiment 4, in text.md
- type: converter lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.4
- numerical_aperture: 0.3125
- wavelength_um: 0.5876
- reading: AI

## Description

A converter that sits between a video lens and the camera and makes the focal length longer, 1.4
times. It keeps the main rays parallel to the axis, so a color prism in the camera works as before.
By Nikon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -19.84093 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3125.
- Field: object heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 1 | 1.713 / 53.97 |  |
| 2 | 11.74 | 3.5 | 1.595 / 35.51 |  |
| 3 | -23.079 | 1 | air |  |
| 4 | -15.158 | 1 | 1.796 / 45.52 |  |
| 5 | 9.857 | 4.314 | air |  |
| 6 | 87.961 | 1 | 1.805 / 25.36 |  |
| 7 | 25.111 | 1 | air |  |
| 8 | 27.343 | 5.5 | 1.516 / 64.12 |  |
| 9 | -10.414 | 16.8616 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1.4 |  | 0.035 | printed | embodiment 4 in text.md |
| bf | paraxial image from the last surface of the table |  | 16.86856 | mm | 0.085 | printed | embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image that the video lens makes. It lies behind the first surface of the
  converter, so its distance has a minus sign.
- The numerical aperture at the object belongs to the f-number of 1.6 of the video lens (1 divided
  by twice 1.6).
- The printed magnification of 1.4 is rounded, 1.431 follows from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
