# Complete optics of a stiff endoscope with five relays, 1.92 mm

- lens: US5731916A/embodiment-14
- source: US5731916A
- example: Embodiment 14 in text.md
- type: endoscope
- elements: 26
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -1.9226
- wavelength_um: 0.5876
- reading: AI

## Description

The whole chain of lenses of a stiff endoscope by Olympus: a small wide-angle objective with a
prism, and five equal relay units of rod lenses (embodiment 12) one behind the other. The picture at
the end has a radius of 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51633 / 64.15 | plate or prism |
| 2 | infinity | 0.2 | air |  |
| 3 | infinity | 0.2 | 1.788 / 47.38 | element 1 |
| 4 | 0.602 | 0.25 | air |  |
| 5 | infinity | 1.2312 | 1.788 / 47.38 | plate or prism |
| 6 | infinity | 2.6688 | 1.788 / 47.38 | stop |
| 7 | -1.999 | 0.83 | air |  |
| 8 | 7.352 | 1.8 | 1.6228 / 57.06 | element 3 |
| 9 | -1.608 | 0.5 | 1.84666 / 23.78 | element 4 |
| 10 | -3.771 | 1.31 | air |  |
| 11 | -1.423 | 0.51 | 1.72825 / 28.46 | element 5 |
| 12 | infinity | 2.26 | 1.788 / 47.38 | element 6 |
| 13 | -2.742 | 8.47 | air |  |
| 14 | 9.784 | 12.42 | 1.6398 / 34.48 | element 7 |
| 15 | 4 | 12.33 | 1.56883 / 56.34 | element 8 |
| 16 | -10.832 | 2 | air |  |
| 17 | 10.832 | 12.33 | 1.56883 / 56.34 | element 9 |
| 18 | -4 | 12.42 | 1.6398 / 34.48 | element 10 |
| 19 | -9.784 | 9 | air |  |
| 20 | 9.784 | 12.42 | 1.6398 / 34.48 | element 11 |
| 21 | 4 | 12.33 | 1.56883 / 56.34 | element 12 |
| 22 | -10.832 | 2 | air |  |
| 23 | 10.832 | 12.33 | 1.56883 / 56.34 | element 13 |
| 24 | -4 | 12.42 | 1.6398 / 34.48 | element 14 |
| 25 | -9.784 | 9 | air |  |
| 26 | 9.784 | 12.42 | 1.6398 / 34.48 | element 15 |
| 27 | 4 | 12.33 | 1.56883 / 56.34 | element 16 |
| 28 | -10.832 | 2 | air |  |
| 29 | 10.832 | 12.33 | 1.56883 / 56.34 | element 17 |
| 30 | -4 | 12.42 | 1.6398 / 34.48 | element 18 |
| 31 | -9.784 | 9 | air |  |
| 32 | 9.784 | 12.42 | 1.6398 / 34.48 | element 19 |
| 33 | 4 | 12.33 | 1.56883 / 56.34 | element 20 |
| 34 | -10.832 | 2 | air |  |
| 35 | 10.832 | 12.33 | 1.56883 / 56.34 | element 21 |
| 36 | -4 | 12.42 | 1.6398 / 34.48 | element 22 |
| 37 | -9.784 | 9 | air |  |
| 38 | 9.784 | 12.42 | 1.6398 / 34.48 | element 23 |
| 39 | 4 | 12.33 | 1.56883 / 56.34 | element 24 |
| 40 | -10.832 | 2 | air |  |
| 41 | 10.832 | 12.33 | 1.56883 / 56.34 | element 25 |
| 42 | -4 | 12.42 | 1.6398 / 34.48 | element 26 |
| 43 | -9.784 | 4.268751 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial focus from the last surface | object at infinity | 4.5 | mm | 0.3 | printed | Embodiment 14 in text.md: the relay units stand 9 mm apart, so each picture lies 4.5 mm behind a unit; exact for an object 15 mm in front |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed: F/6.577 and an image height of 1 mm. The patent prints no focal length; the table gives
  1.92 mm.
- The distance of the object is not printed. With 15.1 mm in front of surface 1 the last picture
  lies 4.5 mm behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
