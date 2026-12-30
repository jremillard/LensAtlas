# Telecentric zoom lens for a measuring projector, 10 to 50 times

- lens: US4637690A/embodiment-2
- source: US4637690A
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

For a profile projector, which throws the enlarged shadow of a workpiece on a screen for measuring.
The lens is telecentric on the side of the workpiece, so the size on the screen hardly changes when
the workpiece is out of focus. By Konishiroku (Konica).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 150.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d14 | s14 | d19 | d24 | F-number |
|---|---|---|---|---|---|---|---|
| 1 | 877.2 | 23.17 | 17.5 | 17 | 39.53 | 1.5 | 6.25 |
| 2 | 877.19 | 20.01 | 32.99 | 32.49 | 18.24 | 10.47 |  |
| 3 | 877.2 | 1.5 | 64.05 | 63.55 | 3.58 | 12.57 | 3.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 95 | 1.51633 / 64.1 |  |
| 2 | infinity | 11 | air |  |
| 3 | 64.232 | 2 | 1.80518 / 25.4 |  |
| 4 | 42.767 | 5 | 1.58913 / 61.1 |  |
| 5 | 125.046 | 0.2 | air |  |
| 6 | 38.508 | 5 | 1.60311 / 60.7 |  |
| 7 | 100.553 | d7 | air |  |
| 8 | 44.178 | 1 | 1.77250 / 49.6 |  |
| 9 | 20.042 | 2.5 | air |  |
| 10 | -921.261 | 1 | 1.80610 / 40.9 |  |
| 11 | 35.452 | 2 | air |  |
| 12 | -61.329 | 1 | 1.71300 / 53.9 |  |
| 13 | 23.352 | 3 | 1.80518 / 25.4 |  |
| 14 | -53.747 | d14 | air |  |
| 15 | 88.004 | 4 | 1.58913 / 61.1 |  |
| 16 | -23.672 | 1 | 1.80518 / 25.4 |  |
| 17 | -238.708 | 0.2 | air |  |
| 18 | 47.928 | 4 | 1.58913 / 61.1 |  |
| 19 | -67.617 | d19 | air |  |
| 20 | 131.879 | 3 | 1.80518 / 25.4 |  |
| 21 | -52.369 | 1.5 | 1.69680 / 55.5 |  |
| 22 | 28.163 | 6 | air |  |
| 23 | -21.594 | 1.5 | 1.51633 / 64.1 |  |
| 24 | -93.858 | d24 | air |  |
| 25 | 463.097 | 6 | 1.69680 / 55.5 |  |
| 26 | -23.798 | 1.2 | 1.83400 / 37.2 |  |
| 27 | -37.089 | 0.2 | air |  |
| 28 | 154.318 | 1.5 | 1.83400 / 37.2 |  |
| 29 | 32.896 | 8.5 | 1.48749 / 70.1 |  |
| 30 | -98.717 | 0.2 | air |  |
| 31 | 40.043 | 5.8 | 1.71300 / 53.9 |  |
| 32 | 225.01 | 50 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 104.51 | mm | 0.418 | printed | list of the variable spaces |
| m_1 | magnification | position 1 | -0.1 |  | 0.0004 | printed | list of the variable spaces, inverse |
| bf_1 | distance from the last surface to the image | position 1 | 50 | mm | 0.15 | printed | W.D. |
| f_2 | focal length | position 2 | 53.47 | mm | 0.214 | printed | list of the variable spaces |
| m_2 | magnification | position 2 | -0.05 |  | 0.0002 | printed | list of the variable spaces, inverse |
| bf_2 | distance from the last surface to the image | position 2 | 50 | mm | 0.15 | printed | W.D. |
| f_3 | focal length | position 3 | 20.25 | mm | 0.081 | printed | list of the variable spaces |
| bf_3 | distance from the last surface to the image | position 3 | 50 | mm | 0.15 | printed | W.D. |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the workpiece to the screen. The table of the patent, and so this file, runs
  the other way, from the screen (radius 150 mm) to the workpiece. The magnification here is
  therefore 1/10, 1/20 and 1/50. The object distance is the printed distance from object to screen
  less the length of the lens and the working distance.
- The printed numerical aperture at the workpiece is 0.08 at 10 times and 0.15 at 50 times. The
  F-number in the table is 1/(2 NA); that of the middle position is not printed.
- The space after surface 14 is 0.5 larger here than printed at all three magnifications. The iris
  stands 0.5 in front of surface 15, which seems to have confused the printed numbers. Only so the
  printed total length, focal lengths, magnifications and working distance come out together.
- The table prints 23.672 for the radius of surface 16. It must be -23.672, as in the first lens:
  only so the focal lengths come out.
- The table prints no index for surface 21, only the Abbe number 55.5. The glass with that number in
  this patent has the index 1.69680.
- The table prints 1.51633 / 61.1 for surface 18. The Abbe number 61.1 belongs to 1.58913, and with
  it the focal lengths come out.
- The table prints 53.55 for the space after surface 14 at 50 times. It must be 63.55: the length of
  the lens is the same at all magnifications.
- The printed magnification of 50 comes out 1.1 % off, 49.4.
- The table was read by an AI from the text of the patent and traced before it was taken.
