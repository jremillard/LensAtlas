# Relay lens for stereo endoscopes, NA 0.156, fourth form

- lens: US5861987A/table-12
- source: US5861987A
- example: Table 12, fourth relay lens of FIG. 14, in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.156
- wavelength_um: 0.5876
- reading: AI

## Description

One relay lens for the tube of a stereo endoscope, by Olympus. It hands a picture on at its natural
size. Several of them stand in a row. It is made of long glass rods, so that little light is lost.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.156.
- Field: object heights up to 2.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.9575 | 15 | 1.801 / 34.97 |  |
| 2 | 4.767 | 13.36 | 1.618 / 63.39 |  |
| 3 | -9.7709 | 2.1 | air |  |
| 4 | 9.7709 | 13.36 | 1.618 / 63.39 |  |
| 5 | -4.767 | 15 | 1.801 / 34.97 |  |
| 6 | -11.9575 | 2 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text, relay in natural size |
| image | image distance from the last surface |  | 2 | mm | 0.01 | printed | table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies in the narrow gap in the middle, by symmetry. It is not printed. Surface 4 is behind
  this gap.
- Length from picture to picture 62.82 mm; printed is focal length divided by length 0.307.
- The table was read by an AI from the text of the patent and traced before it was taken.
