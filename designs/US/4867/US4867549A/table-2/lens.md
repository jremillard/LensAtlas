# Re-imaging system between a photo lens and a television camera

- lens: US4867549A/table-2
- source: US4867549A
- example: Table 2
- type: microscope relay lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.26416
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

- Object at a distance of -2.08 from surface 1.
- Stop: 11.5 behind surface 11, the middle of the space.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1661.828 | 5.4 | 1.90265 / 35.76 |  |
| 2 | -64.69 | 0.1 | air |  |
| 3 | 44.991 | 5.8 | 1.90265 / 35.76 |  |
| 4 | 158.416 | 46.342 | air |  |
| 5 | -265.897 | 1 | 1.51118 / 50.91 |  |
| 6 | 15.822 | 3.5 | air |  |
| 7 | -40.8 | 1 | 1.51118 / 50.91 |  |
| 8 | 24.101 | 3 | 1.90265 / 35.76 |  |
| 9 | -93.381 | 0.996 | air |  |
| 10 | infinity | 76.62 | 1.56883 / 56.04 |  |
| 11 | infinity | 23 | air |  |
| 12 | 107.999 | 1.7 | 1.86074 / 23.00 |  |
| 13 | 29.543 | 5.2 | 1.67025 / 57.58 |  |
| 14 | -100.572 | 3.67 | air |  |
| 15 | 70.377 | 3 | 1.90265 / 35.76 |  |
| 16 | -138.283 | 3.228 | air |  |
| 17 | infinity | 6.5 | 1.51680 / 64.12 |  |
| 18 | infinity | 1.5 | 1.54440 / 70.70 |  |
| 19 | infinity | 33 | 1.60342 / 38.12 |  |
| 20 | infinity | 4 | 1.50657 / 62.00 |  |
| 21 | infinity | 21.486 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -0.26416 |  | 0.00158496 | printed | table |
| bf | back focal length |  | 21.486 | mm | 0.12 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the image that the photo lens makes: it lies 38.39 mm behind the last surface of
  that lens (table 1), and the first field lens is 36.31 mm behind the same surface. So the light
  converges to a point behind the first surface and the object distance is negative.
- Table 1 of the patent lists the photo lens itself. It is not filed: with the printed numbers its
  focal length is 18.65 mm instead of 18 mm and its image distance 38.64 mm instead of 38.39 mm.
- Stop: the text puts it behind the prism (surface 11) and prints no distance.
- The space behind surface 11, which holds the stop, is printed as 2.000 mm in the table and in
  claim 3. A digit is missing: the printed distance of the principal points of the two groups (e2 =
  90.70367) needs 23.04 mm here, and with 23.000 mm the image distance is 21.478 mm (printed 21.486)
  and the magnification -0.2653 (printed -0.26416). With 2.000 mm the magnification would be -0.363.
  The focal lengths of both groups (-55.587 and 37.763 mm) follow from the table as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
