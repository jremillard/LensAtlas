# Relay lens chain for rigid endoscopes, fourth embodiment

- lens: US6163401A/embodiment-4
- source: US6163401A
- example: Fourth embodiment, in text.md
- type: relay lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.097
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
- Stop: surface 19.
- Numerical aperture at the object 0.097.
- Field: object heights up to 2.18.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.929 | 43.7 | 1.62004/30.26 |  |
| 2 | infinity | 2.657 | air |  |
| 3 | 30.2291 | 3 | 1.88300/40.78 |  |
| 4 | -30.2291 | 2.657 | air |  |
| 5 | infinity | 43.7 | 1.62004/36.26 |  |
| 6 | -18.929 | 4 | air |  |
| 7 | infinity | 4 | air |  |
| 8 | 18.929 | 43.7 | 1.62004/36.26 |  |
| 9 | infinity | 2.657 | air |  |
| 10 | 30.2291 | 3 | 1.88300/40.78 |  |
| 11 | -30.2291 | 2.657 | air |  |
| 12 | infinity | 43.7 | 1.62004/36.26 |  |
| 13 | -18.929 | 4 | air |  |
| 14 | infinity | 4 | air |  |
| 15 | 18.929 | 43.7 | 1.62004/36.26 |  |
| 16 | infinity | 2 | 1.56384/60.70 |  |
| 17 | -6.356 | 1 | 1.76182/26.55 |  |
| 18 | -12.8029 | 1.61785 | air |  |
| 19 | infinity | 1.61785 | air | stop |
| 20 | 12.8029 | 1 | 1.76182/26.55 |  |
| 21 | 6.356 | 2 | 1.56384/60.70 |  |
| 22 | infinity | 43.7 | 1.62004/36.26 |  |
| 23 | -18.929 | 4 | air |  |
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

- Total length from object to last image: printed 312.06 mm, the table gives 312.06 mm.
- Image: on the last surface, which is a flat plane in the air like the other pictures between the
  relays.
- Stop: not marked. The text says that the pupil lies at infinity on both sides, so the stop is in
  the plane of symmetry of the last relay, where it is put here as its own surface.
- Image height: printed 2.18 mm. Outer diameter of the lenses: 5.8 mm.
- Abbe number 1 is printed as 30.26; the same glass has 36.26 everywhere else in the table. It is
  kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
