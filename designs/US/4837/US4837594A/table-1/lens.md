# Camera lens with a teleconverter that focuses, 93 mm

- lens: US4837594A/table-1
- source: US4837594A
- example: Table 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 92.8
- wavelength_um: 0.5876
- reading: AI

## Description

A normal lens of six elements for a reflex camera with a converter of five elements behind it, by
Minolta. The converter doubles the focal length. It also focuses: a motor moves it, so an old lens
without a motor gets autofocus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d11 | d19 |
|---|---|---|---|
| 1 | infinity | 2 | 52.179 |
| 2 | 987.1 | 5 | 49.179 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.6 | 3.01 | 1.781/44.5 |  |
| 2 | 341.34 | 0.12 | air |  |
| 3 | 20.07 | 3.45 | 1.7495/50.1 |  |
| 4 | 30.1 | 1.39 | air |  |
| 5 | 71.78 | 1.21 | 1.7006/30.1 |  |
| 6 | 15.91 | 9.42 | air |  |
| 7 | -13.38 | 1.21 | 1.6398/34.7 |  |
| 8 | -75.2 | 3.98 | 1.7545/51.6 |  |
| 9 | -18.2 | 0.12 | air |  |
| 10 | 639.96 | 3.06 | 1.6968/55.5 |  |
| 11 | -33.71 | d11 | air |  |
| 12 | 262.97 | 1.1 | 1.7425/52.5 |  |
| 13 | 16.46 | 8 | 1.5927/35.3 |  |
| 14 | -25.7 | 1.1 | 1.7545/51.6 |  |
| 15 | 71 | 14.31 | air |  |
| 16 | -103.72 | 1.5 | 1.8052/25.4 |  |
| 17 | 112.42 | 0.53 | air |  |
| 18 | 67.08 | 8 | 1.5111/60.5 |  |
| 19 | -31.44 | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_2 | magnification | position 2 | -0.1 |  | 0.006 | printed | text to Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the film is not printed. It was calculated for position 1. The film does not move,
  so in position 2, with the converter 3 mm nearer to it, the object distance follows. The
  magnification there is then -0.095; 1/10 is printed. That proves the table.
- The focal lengths were calculated: 92.8 mm in all, 46.4 mm for the normal lens, -133.3 mm for the
  converter. The patent prints -139.95 mm for the converter.
- US4728980A prints the same table.
- The table was read by an AI from the text of the patent and traced before it was taken.
