# Telecentric rear converter 4x for a video lens f/1.6

- lens: US4588265A/embodiment-5
- source: US4588265A
- example: embodiment 5, in text.md
- type: converter lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 4.0
- numerical_aperture: 0.3125
- wavelength_um: 0.5876
- reading: AI

## Description

A converter that sits between a video lens and the camera and makes the focal length longer, 4
times. It keeps the main rays parallel to the axis, so a color prism in the camera works as before.
By Nikon. It is the converter of embodiment 2 twice, one behind the other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -19.82967 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3125.
- Field: object heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 1 | 1.713 / 53.97 |  |
| 2 | 11.74 | 3.5 | 1.595 / 35.51 |  |
| 3 | -28.926 | 1 | air |  |
| 4 | -21.533 | 1 | 1.796 / 45.52 |  |
| 5 | 8.784 | 12.312 | air |  |
| 6 | 43.024 | 1 | 1.805 / 25.36 |  |
| 7 | 22.856 | 2.5 | air |  |
| 8 | 72.604 | 5 | 1.516 / 64.12 |  |
| 9 | -12.466 | 1.323 | air |  |
| 10 | 20 | 1 | 1.713 / 53.97 |  |
| 11 | 11.74 | 3.5 | 1.595 / 35.51 |  |
| 12 | -28.926 | 1 | air |  |
| 13 | -21.533 | 1 | 1.796 / 45.52 |  |
| 14 | 8.784 | 12.312 | air |  |
| 15 | 43.024 | 1 | 1.805 / 25.36 |  |
| 16 | 22.856 | 2.5 | air |  |
| 17 | 72.604 | 5 | 1.516 / 64.12 |  |
| 18 | -12.466 | 20.99649 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 4 |  | 0.04 | printed | embodiment 5 in text.md |
| bf | paraxial image from the last surface of the table |  | 21.153 | mm | 0.17 | printed | embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image that the video lens makes. It lies behind the first surface of the
  converter, so its distance has a minus sign.
- The numerical aperture at the object belongs to the f-number of 1.6 of the video lens (1 divided
  by twice 1.6).
- The table was read by an AI from the text of the patent and traced before it was taken.
