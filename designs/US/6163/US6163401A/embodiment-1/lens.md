# Relay lens chain for rigid endoscopes, first embodiment

- lens: US6163401A/embodiment-1
- source: US6163401A
- example: First embodiment, in text.md
- type: relay lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.101
- wavelength_um: 0.5876
- reading: AI

## Description

A chain of relay lenses by Olympus for the tube of a rigid endoscope. Several relays in a row hand
the picture on at natural size. Most of them are cheap single glass rods without any color
correction; only the last one has cemented lenses, which take away the color errors of all the
others.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.101.
- Field: object heights up to 2.18.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.8851 | 48 | 1.69680/55.53 |  |
| 2 | -22.8851 | 8 | air |  |
| 3 | 22.8851 | 48 | 1.69680/55.53 |  |
| 4 | -22.8851 | 4 | air |  |
| 5 | infinity | 4 | air |  |
| 6 | 22.8851 | 48 | 1.69680/55.53 |  |
| 7 | -22.8851 | 8 | air |  |
| 8 | 22.8851 | 48 | 1.69680/55.53 |  |
| 9 | -22.8851 | 4 | air |  |
| 10 | infinity | 4 | air |  |
| 11 | 20.5 | 43.308 | 1.65160/58.52 |  |
| 12 | -7.6466 | 1 | 1.78472/25.71 |  |
| 13 | -16.1743 | 4 | air |  |
| 14 | infinity | 4 | air | stop |
| 15 | 16.1743 | 1 | 1.78472/25.71 |  |
| 16 | 7.6466 | 43.308 | 1.65160/58.52 |  |
| 17 | -20.5 | 4 | air |  |
| 18 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.001 | printed | text below the table |
| image | image distance from the last surface |  | 0 | mm | 0.003 | printed | the last plane of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Total length from object to last image: printed 328.62 mm, the table gives 328.62 mm.
- Image: on the last surface, which is a flat plane in the air like the other pictures between the
  relays.
- Stop: not marked. The text says that the pupil lies at infinity on both sides, so the stop is in
  the plane of symmetry of the last relay, where it is put here as its own surface.
- Image height: printed 2.18 mm. Outer diameter of the lenses: 5.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
