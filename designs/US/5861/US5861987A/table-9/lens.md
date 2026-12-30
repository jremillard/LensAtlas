# Relay lens for stereo endoscopes, NA 0.133, first form

- lens: US5861987A/table-9
- source: US5861987A
- example: Table 9, first relay lens of FIG. 14, in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.133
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

- Object at a distance of 4 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.133.
- Field: object heights up to 3.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.4959 | 57 | 1.6968 / 55.53 |  |
| 2 | -52.6793 | 1 | air |  |
| 3 | 44.2526 | 4 | 1.80518 / 25.43 |  |
| 4 | 17.7268 | 6 | 1.6516 / 58.52 |  |
| 5 | -40.4198 | 1 | air |  |
| 6 | 52.6793 | 57 | 1.6968 / 55.53 |  |
| 7 | -26.4959 | 4 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text, relay in natural size |
| image | image distance from the last surface |  | 4 | mm | 0.01 | printed | table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle lens group sits in the plane of symmetry. No stop is printed.
- Length from picture to picture 134 mm; printed is focal length divided by length 0.248.
- The table was read by an AI from the text of the patent and traced before it was taken.
