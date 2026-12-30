# Telecentric zoom lens for a measuring projector, 10 to 50 times

- lens: US4637690A/embodiment-1
- source: US4637690A
- example: Embodiment 1, in text.md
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
| 1 | 863.4 | 24.5 | 18.44 | 17.94 | 41.44 | 2.25 | 7.14 |
| 2 | 863.39 | 21.4 | 34.99 | 34.49 | 19.45 | 10.8 |  |
| 3 | 863.4 | 3.45 | 65.27 | 64.77 | 4.09 | 13.82 | 3.57 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 107 | 1.51633 / 64.1 |  |
| 2 | infinity | 17.22 | air |  |
| 3 | 64.845 | 1.7 | 1.80518 / 25.4 |  |
| 4 | 42.39 | 4.93 | 1.58913 / 61.1 |  |
| 5 | 140.576 | 0.2 | air |  |
| 6 | 41.085 | 4.8 | 1.58913 / 61.1 |  |
| 7 | 114.332 | d7 | air |  |
| 8 | 46.393 | 1 | 1.77250 / 49.6 |  |
| 9 | 20.59 | 2.3 | air |  |
| 10 | -352.16 | 0.97 | 1.80610 / 40.9 |  |
| 11 | 34.774 | 1.9 | air |  |
| 12 | -62.194 | 1 | 1.71300 / 53.9 |  |
| 13 | 23.12 | 3.3 | 1.80518 / 25.4 |  |
| 14 | -54.372 | d14 | air |  |
| 15 | 81.608 | 2.5 | 1.58913 / 61.1 |  |
| 16 | -24.5 | 1.1 | 1.80518 / 25.4 |  |
| 17 | -165.546 | 0.2 | air |  |
| 18 | 48.618 | 2.73 | 1.51633 / 64.1 |  |
| 19 | -59.558 | d19 | air |  |
| 20 | 108.07 | 2.82 | 1.80518 / 25.4 |  |
| 21 | -51.916 | 1.3 | 1.71300 / 53.9 |  |
| 22 | 28.798 | 5.5 | air |  |
| 23 | -20.844 | 1.3 | 1.58913 / 61.1 |  |
| 24 | -62.31 | d24 | air |  |
| 25 | 883.446 | 6.1 | 1.71300 / 53.9 |  |
| 26 | -23.908 | 1.2 | 1.83400 / 37.2 |  |
| 27 | -36.694 | 0.2 | air |  |
| 28 | 200.244 | 1.2 | 1.83400 / 37.2 |  |
| 29 | 31.183 | 7.6 | 1.48749 / 70.1 |  |
| 30 | -99.761 | 0.2 | air |  |
| 31 | 38.744 | 5.5 | 1.69680 / 55.5 |  |
| 32 | 239.719 | 50.6 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 104.05 | mm | 0.416 | printed | list of the variable spaces |
| m_1 | magnification | position 1 | -0.1 |  | 0.0004 | printed | list of the variable spaces, inverse |
| bf_1 | distance from the last surface to the image | position 1 | 50.6 | mm | 0.15 | printed | W.D. |
| f_2 | focal length | position 2 | 53.45 | mm | 0.214 | printed | list of the variable spaces |
| m_2 | magnification | position 2 | -0.05 |  | 0.0002 | printed | list of the variable spaces, inverse |
| bf_2 | distance from the last surface to the image | position 2 | 50.6 | mm | 0.15 | printed | W.D. |
| f_3 | focal length | position 3 | 20.06 | mm | 0.08 | printed | list of the variable spaces |
| m_3 | magnification | position 3 | -0.02 |  | 8e-05 | printed | list of the variable spaces, inverse |
| bf_3 | distance from the last surface to the image | position 3 | 50.6 | mm | 0.15 | printed | W.D. |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the workpiece to the screen. The table of the patent, and so this file, runs
  the other way, from the screen (radius 150 mm) to the workpiece. The magnification here is
  therefore 1/10, 1/20 and 1/50. The object distance is the printed distance from object to screen
  less the length of the lens and the working distance.
- The printed numerical aperture at the workpiece is 0.07 at 10 times and 0.14 at 50 times. The
  F-number in the table is 1/(2 NA); that of the middle position is not printed.
- The space after surface 14 is 0.5 smaller here than printed at all three magnifications. The iris
  stands 0.5 in front of surface 15, which seems to have confused the printed numbers. Only so the
  printed total length, focal lengths, magnifications and working distance come out together.
- The table prints -52.160 for the radius of surface 10, the claim of the patent -352.16. The claim
  is right: with -52.16 the focal length is 91 in place of 104.
- The table was read by an AI from the text of the patent and traced before it was taken.
