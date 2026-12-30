# Re-imaging system between a photo lens and a television camera

- lens: US4867549A/table-3
- source: US4867549A
- example: Table 3
- type: microscope relay lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.3697
- wavelength_um: 0.5876
- reading: AI

## Description

Two field lenses, a negative group, an erecting prism unfolded to a plane block, a positive group
and a color-splitting prism. It makes the image of a 35 mm camera lens smaller for a camera tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -3.58 from surface 1.
- Stop: 15.55 behind surface 13, the middle of the space.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1555.419 | 5.5 | 1.90265 / 35.7 |  |
| 2 | -103.087 | 1 | air |  |
| 3 | 41.84 | 8.5 | 1.90265 / 35.7 |  |
| 4 | 432.93 | 25.5 | air |  |
| 5 | 93.787 | 6 | 1.86074 / 23.0 |  |
| 6 | -51.472 | 1.5 | air |  |
| 7 | -30.505 | 1.5 | 1.51680 / 64.1 |  |
| 8 | 13.863 | 10 | air |  |
| 9 | -14.181 | 1.5 | 1.72825 / 28.3 |  |
| 10 | 93.203 | 7 | 1.79668 / 45.4 |  |
| 11 | -18.807 | 1.5 | air |  |
| 12 | infinity | 79 | 1.90265 / 35.7 |  |
| 13 | infinity | 31.1 | air |  |
| 14 | 169.708 | 2.5 | 1.61266 / 44.4 |  |
| 15 | 108.088 | 5 | 1.49782 / 82.6 |  |
| 16 | -46.362 | 0.7 | air |  |
| 17 | 53.378 | 5 | 1.59319 / 67.9 |  |
| 18 | -44.517 | 2 | 1.84042 / 43.3 |  |
| 19 | -272.067 | 13.64 | air |  |
| 20 | infinity | 1.5 | 1.54440 / 70.7 |  |
| 21 | infinity | 7 | 1.51680 / 64.1 |  |
| 22 | infinity | 50.5 | 1.69680 / 55.6 |  |
| 23 | infinity | 10 | 1.51680 / 64.1 |  |
| 24 | infinity | 10.23 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -0.3697 |  | 0.0022182 | printed | table |
| bf | back focal length |  | 10.23 | mm | 0.12 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image that the photo lens makes: it lies 38.39 mm behind the last surface of
  that lens (table 1), and the first field lens is 34.81 mm behind the same surface. So the light
  converges to a point behind the first surface and the object distance is negative.
- Table 1 of the patent lists the photo lens itself. It is not filed: with the printed numbers its
  focal length is 18.65 mm instead of 18 mm and its image distance 38.64 mm instead of 38.39 mm.
- Stop: the text puts it behind the prism (surface 13) and prints no distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
