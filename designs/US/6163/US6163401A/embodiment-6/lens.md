# Relay lens chain for rigid endoscopes, sixth embodiment

- lens: US6163401A/embodiment-6
- source: US6163401A
- example: Sixth embodiment, in text.md
- type: relay lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.083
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

- Object at a distance of 2 from surface 1.
- Stop: surface 33.
- Numerical aperture at the object 0.083.
- Field: object heights up to 1.23.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.942 | 26.01 | 1.62004/36.26 |  |
| 2 | infinity | 2.3343 | air |  |
| 3 | 18.2085 | 3 | 1.88300/40.78 |  |
| 4 | -18.2085 | 2.3343 | air |  |
| 5 | infinity | 26.01 | 1.62004/36.26 |  |
| 6 | -11.942 | 2 | air |  |
| 7 | infinity | 2 | air |  |
| 8 | 11.942 | 26.01 | 1.62004/36.26 |  |
| 9 | infinity | 2.3343 | air |  |
| 10 | 18.2085 | 3 | 1.88300/40.78 |  |
| 11 | -18.2085 | 2.3343 | air |  |
| 12 | infinity | 26.01 | 1.62004/36.26 |  |
| 13 | -11.942 | 2 | air |  |
| 14 | infinity | 2 | air |  |
| 15 | 11.942 | 26.01 | 1.62004/36.26 |  |
| 16 | infinity | 2.3343 | air |  |
| 17 | 18.2085 | 3 | 1.88300/40.78 |  |
| 18 | -18.2085 | 2.3343 | air |  |
| 19 | infinity | 26.01 | 1.62004/36.26 |  |
| 20 | -11.942 | 2 | air |  |
| 21 | infinity | 2 | air |  |
| 22 | 11.942 | 26.01 | 1.62004/36.26 |  |
| 23 | infinity | 2.3343 | air |  |
| 24 | 18.2085 | 3 | 1.88300/40.78 |  |
| 25 | -18.2085 | 2.3343 | air |  |
| 26 | infinity | 26.01 | 1.62004/36.26 |  |
| 27 | -11.942 | 2 | air |  |
| 28 | infinity | 2 | air |  |
| 29 | 11.942 | 26.01 | 1.62004/36.26 |  |
| 30 | infinity | 2.5 | 1.69680/55.53 |  |
| 31 | -3.0905 | 1 | 1.80518/25.43 |  |
| 32 | -9.8439 | 1.1288 | air |  |
| 33 | infinity | 1.1288 | air | stop |
| 34 | 9.8439 | 1 | 1.80518/25.43 |  |
| 35 | 3.0905 | 2.5 | 1.69680/55.53 |  |
| 36 | infinity | 26.01 | 1.62004/36.26 |  |
| 37 | -11.942 | 2 | air |  |
| 38 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.001 | printed | text below the table |
| image | image distance from the last surface |  | 0 | mm | 0.003 | printed | the last plane of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Total length from object to last image: printed 320.03 mm, the table gives 320.03 mm.
- Image: on the last surface, which is a flat plane in the air like the other pictures between the
  relays.
- Stop: not marked. The text says that the pupil lies at infinity on both sides, so the stop is in
  the plane of symmetry of the last relay, where it is put here as its own surface.
- Image height: printed 1.23 mm. Outer diameter of the lenses: 3.1 mm.
- The indices skip number 15; the lens is complete.
- The table was read by an AI from the text of the patent and traced before it was taken.
