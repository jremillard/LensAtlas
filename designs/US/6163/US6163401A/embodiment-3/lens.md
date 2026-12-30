# Relay lens chain for rigid endoscopes, third embodiment

- lens: US6163401A/embodiment-3
- source: US6163401A
- example: Third embodiment, in text.md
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
- Stop: surface 17.
- Numerical aperture at the object 0.1.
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
| 11 | 43.6995 | 5 | 1.88300/40.78 |  |
| 12 | -6.5907 | 1 | air |  |
| 13 | -4.8021 | 2 | 1.69895/30.12 |  |
| 14 | infinity | 32 | 1.58913/61.18 |  |
| 15 | -7.423 | 1 | 1.78472/25.71 |  |
| 16 | -13.031 | 0.5 | air |  |
| 17 | infinity | 0.5 | air | stop |
| 18 | 13.031 | 1 | 1.78472/25.71 |  |
| 19 | 7.423 | 32 | 1.58913/61.18 |  |
| 20 | infinity | 2 | 1.69895/30.12 |  |
| 21 | 4.8021 | 1 | air |  |
| 22 | 6.5907 | 5 | 1.88300/40.78 |  |
| 23 | -43.5996 | 4 | air |  |
| 24 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.001 | printed | text below the table |
| image | image distance from the last surface |  | 0 | mm | 0.003 | printed | the last plane of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Total length from object to last image: printed 315 mm, the table gives 315.00 mm.
- Image: on the last surface, which is a flat plane in the air like the other pictures between the
  relays.
- Stop: not marked. The text says that the pupil lies at infinity on both sides, so the stop is in
  the plane of symmetry of the last relay, where it is put here as its own surface.
- Image height: printed 2.18 mm. Outer diameter of the lenses: 5.8 mm.
- Radius 22 is printed as -43.5996, radius 11 as 43.6995. By symmetry both should be equal, so two
  digits have changed places in one of them. The effect is tiny; both are kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
