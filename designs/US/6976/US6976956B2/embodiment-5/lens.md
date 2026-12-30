# Stereo endoscope with relay lenses, embodiment 5

- lens: US6976956B2/embodiment-5
- source: US6976956B2
- example: Table 4, embodiment 5, in text.md
- type: endoscope
- elements: 37
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.12759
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
| 3 | 2.8586 | 1 | 1.883 / 40.8 |  |
| 4 | 0.7279 | 0.466 | air |  |
| 5 | infinity | 0.4 | 1.883 / 40.8 |  |
| 6 | infinity | 2.216 | 1.883 / 40.8 | stop |
| 7 | -2.9043 | 0.3 | air |  |
| 8 | -5.6042 | 0.4 | 1.62004 / 36.3 |  |
| 9 | 5.6154 | 0.888 | 1.788 / 47.4 |  |
| 10 | -3.6606 | 0.3 | air |  |
| 11 | 7.1344 | 1.764 | 1.618 / 63.4 |  |
| 12 | -1.7751 | 0.597 | 1.84666 / 23.8 |  |
| 13 | -2.5646 | 0.302 | air |  |
| 14 | -2.1629 | 0.4 | 1.78472 / 25.7 |  |
| 15 | -4.7832 | 0.4 | 1.6968 / 55.5 |  |
| 16 | -3.9862 | 7.5 | air |  |
| 17 | 18.1763 | 37.73 | 1.51633 / 64.1 |  |
| 18 | -8.552 | 6.67 | 1.85026 / 32.2 |  |
| 19 | -23.4978 | 0.3 | air |  |
| 20 | 39.124 | 1 | 1.8061 / 40.9 |  |
| 21 | infinity | 10 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | 1.8061 / 40.9 |  |
| 23 | -39.124 | 0.3 | air |  |
| 24 | 23.4978 | 6.67 | 1.85026 / 32.2 |  |
| 25 | 8.552 | 37.73 | 1.51633 / 64.1 |  |
| 26 | -18.1763 | 10 | air |  |
| 27 | 18.1763 | 37.73 | 1.51633 / 64.1 |  |
| 28 | -8.552 | 6.67 | 1.85026 / 32.2 |  |
| 29 | -23.4978 | 0.3 | air |  |
| 30 | 39.124 | 1 | 1.8061 / 40.9 |  |
| 31 | infinity | 10 | 1.51633 / 64.1 |  |
| 32 | infinity | 1 | 1.8061 / 40.9 |  |
| 33 | -39.124 | 0.3 | air |  |
| 34 | 23.4978 | 6.67 | 1.85026 / 32.2 |  |
| 35 | 8.552 | 37.73 | 1.51633 / 64.1 |  |
| 36 | -18.1763 | 10 | air |  |
| 37 | 18.1763 | 37.73 | 1.51633 / 64.1 |  |
| 38 | -8.552 | 6.67 | 1.85026 / 32.2 |  |
| 39 | -23.4978 | 0.3 | air |  |
| 40 | 39.124 | 1 | 1.8061 / 40.9 |  |
| 41 | infinity | 10 | 1.51633 / 64.1 |  |
| 42 | infinity | 1 | 1.8061 / 40.9 |  |
| 43 | -39.124 | 0.3 | air |  |
| 44 | 23.4978 | 6.67 | 1.85026 / 32.2 |  |
| 45 | 8.552 | 37.73 | 1.51633 / 64.1 |  |
| 46 | -18.1763 | 15 | air |  |
| 47 | -15.9408 | 7 | 1.816 / 46.6 |  |
| 48 | -10.5614 | 1.898 | air |  |
| 49 | 20.0434 | 1 | 1.72916 / 54.7 |  |
| 50 | 11.2226 | 1.852 | 1.7552 / 27.5 |  |
| 51 | 8.3607 | 6.099 | air |  |
| 52 | -24.1926 | 3.535 | 1.5927 / 35.3 |  |
| 53 | 9.6335 | 9.958 | 1.618 / 63.4 |  |
| 54 | -27.0337 | 0.3 | air |  |
| 55 | 22.5105 | 7 | 1.72916 / 54.7 |  |
| 56 | 317.0029 | 102.172 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | object at 42 mm | 102.172 | mm | 0.204 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. 42 mm is found by calculation: with this distance all nine tables of
  the patent give the printed image distance within 0.05 %.
- Magnification: not printed, it follows from the table.
- Aperture and field: not printed. The stop diameter is a choice. An object height of 24 mm at 42 mm
  is 30 degrees to the side, and the picture is sharp there.
- The light meets mirrors and prisms behind the relay lenses. They are drawn straight here.
- The table was read by an AI from the text of the patent and traced before it was taken.
