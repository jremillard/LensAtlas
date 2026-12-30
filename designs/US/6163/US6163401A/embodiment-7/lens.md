# Relay lens chain for rigid endoscopes, seventh embodiment

- lens: US6163401A/embodiment-7
- source: US6163401A
- example: Seventh embodiment, in text.md
- type: relay lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.1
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
- Stop: surface 20.
- Numerical aperture at the object 0.1.
- Field: object heights up to 2.18.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.1053 | 3 | 1.88300/40.78 |  |
| 2 | -51.1053 | 27.5 | air |  |
| 3 | 26.3094 | 3 | 1.77250/49.60 |  |
| 4 | -26.3094 | 27.5 | air |  |
| 5 | 51.1053 | 3 | 1.88300/40.78 |  |
| 6 | -51.1053 | 4 | air |  |
| 7 | infinity | 4 | air |  |
| 8 | 51.1053 | 3 | 1.88300/40.78 |  |
| 9 | -51.1053 | 27.5 | air |  |
| 10 | 26.3094 | 3 | 1.77250/49.60 |  |
| 11 | -26.3094 | 27.5 | air |  |
| 12 | 51.1053 | 3 | 1.88300/40.78 |  |
| 13 | -51.1053 | 4 | air |  |
| 14 | infinity | 4 | air |  |
| 15 | 51.1053 | 3 | 1.88300/40.78 |  |
| 16 | -51.1053 | 25.3913 | air |  |
| 17 | 68.257 | 3 | 1.58913/61.18 |  |
| 18 | -6.9277 | 1 | 1.84666/23.78 |  |
| 19 | -14.8299 | 0.5 | air |  |
| 20 | infinity | 0.5 | air | stop |
| 21 | 14.8299 | 1 | 1.84666/23.78 |  |
| 22 | 6.9277 | 3 | 1.58913/61.18 |  |
| 23 | -68.257 | 25.3913 | air |  |
| 24 | 51.1053 | 3 | 1.88300/40.78 |  |
| 25 | -51.1053 | 4 | air |  |
| 26 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.001 | printed | text below the table |
| image | image distance from the last surface |  | 0 | mm | 0.003 | printed | the last plane of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Total length from object to last image: printed 217.78 mm, the table gives 217.78 mm.
- Image: on the last surface, which is a flat plane in the air like the other pictures between the
  relays.
- Stop: not marked. The text says that the pupil lies at infinity on both sides, so the stop is in
  the plane of symmetry of the last relay, where it is put here as its own surface.
- Image height: printed 2.18 mm. Outer diameter of the lenses: 5.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
