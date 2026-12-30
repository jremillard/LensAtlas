# Stereo endoscope with relay lenses, embodiment 4

- lens: US6976956B2/embodiment-4
- source: US6976956B2
- example: Table 3, embodiment 4, in text.md
- type: endoscope
- elements: 37
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.12754
- wavelength_um: 0.5876
- reading: AI

## Description

The whole lens train of one stereo endoscope for surgery, by Olympus. A tiny wide-angle lens at the
tip makes a picture, and three relay lenses of long glass rods carry it through the tube. A last
lens group projects it onto a camera. Two such tips side by side can share the relay lenses and give
a picture for each eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 42 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.003.
- Field: object heights up to 24.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.7682 / 71.8 |  |
| 2 | infinity | 0.3 | air |  |
| 3 | 2.666 | 1 | 1.883 / 40.8 |  |
| 4 | 0.6568 | 0.465 | air |  |
| 5 | infinity | 0.4 | 1.883 / 40.8 |  |
| 6 | infinity | 2.938 | 1.883 / 40.8 | stop |
| 7 | -2.9259 | 0.3 | air |  |
| 8 | -10.3818 | 0.4 | 1.62004 / 36.3 |  |
| 9 | 15.1216 | 0.562 | 1.788 / 47.4 |  |
| 10 | -4.9186 | 0.3 | air |  |
| 11 | 6.1372 | 1.797 | 1.618 / 63.4 |  |
| 12 | -1.8144 | 1.075 | 1.84666 / 23.8 |  |
| 13 | -2.686 | 0.3 | air |  |
| 14 | -2.2723 | 0.615 | 1.78472 / 25.7 |  |
| 15 | -14.0716 | 0.437 | 1.6968 / 55.5 |  |
| 16 | -4.9749 | 7.5 | air |  |
| 17 | 18.432 | 37.23 | 1.51633 / 64.1 |  |
| 18 | -8.3411 | 6.671 | 1.85026 / 32.3 |  |
| 19 | -24.0584 | 0.3 | air |  |
| 20 | 36.1875 | 1 | 1.8061 / 40.9 |  |
| 21 | infinity | 10 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | 1.8061 / 40.9 |  |
| 23 | -36.1875 | 0.3 | air |  |
| 24 | 24.0584 | 6.671 | 1.85026 / 32.3 |  |
| 25 | 8.3411 | 37.23 | 1.51633 / 64.1 |  |
| 26 | -18.432 | 10 | air |  |
| 27 | 18.432 | 37.23 | 1.51633 / 64.1 |  |
| 28 | -8.3411 | 6.671 | 1.85026 / 32.3 |  |
| 29 | -24.0584 | 0.3 | air |  |
| 30 | 36.1875 | 1 | 1.8061 / 40.9 |  |
| 31 | infinity | 10 | 1.51633 / 64.1 |  |
| 32 | infinity | 1 | 1.8061 / 40.9 |  |
| 33 | -36.1875 | 0.3 | air |  |
| 34 | 24.0584 | 6.671 | 1.85026 / 32.3 |  |
| 35 | 8.3411 | 37.23 | 1.51633 / 64.1 |  |
| 36 | -18.432 | 10 | air |  |
| 37 | 18.432 | 37.23 | 1.51633 / 64.1 |  |
| 38 | -8.3411 | 6.671 | 1.85026 / 32.3 |  |
| 39 | -24.0584 | 0.3 | air |  |
| 40 | 36.1875 | 1 | 1.8061 / 40.9 |  |
| 41 | infinity | 10 | 1.51633 / 64.1 |  |
| 42 | infinity | 1 | 1.8061 / 40.9 |  |
| 43 | -36.1875 | 0.3 | air |  |
| 44 | 24.0584 | 6.671 | 1.85026 / 32.3 |  |
| 45 | 8.3411 | 37.23 | 1.51633 / 64.1 |  |
| 46 | -18.432 | 5 | air |  |
| 47 | infinity | 6 | air | flat mirror, light path drawn straight |
| 48 | infinity | 9 | air | flat mirror, light path drawn straight |
| 49 | -15.7631 | 4.949 | 1.816 / 46.6 |  |
| 50 | -8.9021 | 2.525 | air |  |
| 51 | 9.9691 | 4.48 | 1.72916 / 54.7 |  |
| 52 | -16.7003 | 2.578 | 1.7552 / 27.5 |  |
| 53 | 4.2972 | 3.722 | air |  |
| 54 | 52.6411 | 1 | 1.5927 / 35.3 |  |
| 55 | 117.6536 | 7.067 | 1.618 / 63.4 |  |
| 56 | -77.995 | 1.037 | air |  |
| 57 | 8.7799 | 7 | 1.72916 / 54.7 |  |
| 58 | 13.9542 | 49.995 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | object at 42 mm | 49.995 | mm | 0.1 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index of surface 11: 1.618 here. The patents US6306082B1 and US5743846A have 1.60311 with the same
  Abbe number 63.4, which does not go together.
- Object distance: not printed. 42 mm is found by calculation: with this distance all nine tables of
  the patent give the printed image distance within 0.05 %.
- Magnification: not printed, it follows from the table.
- Aperture and field: not printed. The stop diameter is a choice. An object height of 24 mm at 42 mm
  is 30 degrees to the side, and the picture is sharp there.
- The light meets mirrors and prisms behind the relay lenses. They are drawn straight here.
- The table was read by an AI from the text of the patent and traced before it was taken.
