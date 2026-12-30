# Stereo endoscope with relay lenses, embodiment 6

- lens: US6976956B2/embodiment-6
- source: US6976956B2
- example: Table 5, embodiment 6, in text.md
- type: endoscope
- elements: 37
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.12979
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
| 3 | 2.5311 | 1 | 1.883 / 40.8 |  |
| 4 | 0.6002 | 0.483 | air |  |
| 5 | infinity | 0.492 | 1.883 / 40.8 |  |
| 6 | infinity | 2.925 | 1.883 / 40.8 | stop |
| 7 | -2.9244 | 0.3 | air |  |
| 8 | -20.111 | 0.5 | 1.62004 / 36.3 |  |
| 9 | 10.9637 | 0.607 | 1.788 / 47.4 |  |
| 10 | -6.2777 | 0.3 | air |  |
| 11 | 6.1192 | 1.86 | 1.618 / 63.4 |  |
| 12 | -1.8981 | 0.81 | 1.84666 / 23.8 |  |
| 13 | -2.7109 | 0.302 | air |  |
| 14 | -2.2811 | 0.4 | 1.78472 / 25.7 |  |
| 15 | -13.8892 | 1.289 | 1.6968 / 55.5 |  |
| 16 | -5.43 | 7.5 | air |  |
| 17 | 18.4228 | 37.662 | 1.51633 / 64.1 |  |
| 18 | -8.3677 | 6.665 | 1.85026 / 32.3 |  |
| 19 | -24.4094 | 0.3 | air |  |
| 20 | 35.7941 | 1 | 1.8061 / 40.9 |  |
| 21 | infinity | 10 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | 1.8061 / 40.9 |  |
| 23 | -35.7941 | 0.3 | air |  |
| 24 | 24.4094 | 6.665 | 1.85026 / 32.3 |  |
| 25 | 8.3677 | 37.662 | 1.51633 / 64.1 |  |
| 26 | -18.4228 | 10 | air |  |
| 27 | 18.4228 | 37.662 | 1.51633 / 64.1 |  |
| 28 | -8.3677 | 6.665 | 1.85026 / 32.3 |  |
| 29 | -24.4094 | 0.3 | air |  |
| 30 | 35.7941 | 1 | 1.8061 / 40.9 |  |
| 31 | infinity | 10 | 1.51633 / 64.1 |  |
| 32 | infinity | 1 | 1.8061 / 40.9 |  |
| 33 | -35.7941 | 0.3 | air |  |
| 34 | 24.4094 | 6.665 | 1.85026 / 32.3 |  |
| 35 | 8.3677 | 37.662 | 1.51633 / 64.1 |  |
| 36 | -18.4228 | 10 | air |  |
| 37 | 18.4228 | 37.662 | 1.51633 / 64.1 |  |
| 38 | -8.3677 | 6.665 | 1.85026 / 32.3 |  |
| 39 | -24.4094 | 0.3 | air |  |
| 40 | 35.7941 | 1 | 1.8061 / 40.9 |  |
| 41 | infinity | 10 | 1.51633 / 64.1 |  |
| 42 | infinity | 1 | 1.8061 / 40.9 |  |
| 43 | -35.7941 | 0.3 | air |  |
| 44 | 24.4094 | 6.665 | 1.85026 / 32.3 |  |
| 45 | 8.3677 | 37.662 | 1.51633 / 64.1 |  |
| 46 | -18.4228 | 5 | air |  |
| 47 | infinity | 11 | air |  |
| 48 | -10.3813 | 5.655 | 1.816 / 46.6 |  |
| 49 | -8.889 | 0.483 | air |  |
| 50 | 7.4696 | 3.769 | 1.72916 / 54.7 |  |
| 51 | 181.6429 | 2.093 | 1.7552 / 27.5 |  |
| 52 | 4.446 | 3.047 | air |  |
| 53 | -30.7603 | 1.001 | 1.5927 / 35.3 |  |
| 54 | 41.5845 | 1.706 | 1.618 / 63.4 |  |
| 55 | -17.8259 | 0.342 | air |  |
| 56 | 7.79775 | 5.749 | 1.72916 / 54.7 |  |
| 57 | 12.6259 | 39.986 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | object at 42 mm | 39.986 | mm | 0.08 | printed | table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 56: the radius is printed as 7.9775. It is 7.79775 here: with it the image distance is
  39.986 mm as printed, and without it 46.3 mm. No other single change of a digit fits as well.
- Thickness 38 is printed as 6.655; the other relay lenses and the patent US6306082B1 have 6.665.
- Object distance: not printed. 42 mm is found by calculation: with this distance all nine tables of
  the patent give the printed image distance within 0.05 %.
- Magnification: not printed, it follows from the table.
- Aperture and field: not printed. The stop diameter is a choice. An object height of 24 mm at 42 mm
  is 30 degrees to the side, and the picture is sharp there.
- The light meets mirrors and prisms behind the relay lenses. They are drawn straight here.
- The table was read by an AI from the text of the patent and traced before it was taken.
