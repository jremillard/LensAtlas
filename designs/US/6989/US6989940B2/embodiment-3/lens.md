# Zoom projection lens, 1.4 times

- lens: US6989940B2/embodiment-3
- source: US6989940B2
- example: Table 7, in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens for projectors with light valves. The table runs from the screen to the panel. The
flat glass at the end stands for the color prism. By Fujinon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.084 behind surface 14, the middle of the space.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d11 | d14 | d17 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | inf | 0.419 | 0.004 | 0.168 | 0.417 | 2.04 | 15 |
| 2 | inf | 0.251 | 0.033 | 0.303 | 0.422 | 2.23 | 12.4 |
| 3 | inf | 0.117 | 0.077 | 0.425 | 0.39 | 2.4 | 10.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.991 | 0.092 | 1.83400 / 37.2 |  |
| 2 | 16.98 | 0.241 | air |  |
| 3 | infinity | 0.041 | 1.49700 / 81.5 |  |
| 4 | 0.719 | 0.242 | air |  |
| 5 | -1.261 | 0.038 | 1.64769 / 33.8 |  |
| 6 | 2.826 | 0.05 | 1.83481 / 42.7 |  |
| 7 | infinity | d7 | air |  |
| 8 | 2.265 | 0.105 | 1.75500 / 52.3 |  |
| 9 | -2.265 | 0.157 | air |  |
| 10 | 0.793 | 0.076 | 1.80400 / 46.6 |  |
| 11 | 3.239 | d11 | air |  |
| 12 | 0.716 | 0.105 | 1.65160 / 58.6 |  |
| 13 | -1.715 | 0.032 | 1.69895 / 30.1 |  |
| 14 | 0.434 | d14 | air |  |
| 15 | -1.305 | 0.029 | 1.65160 / 58.6 |  |
| 16 | 0.464 | 0.107 | 1.80100 / 39.5 |  |
| 17 | -7.812 | d17 | air |  |
| 18 | -0.56 | 0.035 | 1.75520 / 25.7 |  |
| 19 | 6.234 | 0.021 | air |  |
| 20 | -4.621 | 0.103 | 1.80400 / 46.6 |  |
| 21 | -0.693 | 0.004 | air |  |
| 22 | 2.724 | 0.074 | 1.80400 / 46.6 |  |
| 23 | -3.441 | 0.022 | air |  |
| 24 | 1.059 | 0.154 | 1.61800 / 63.3 |  |
| 25 | infinity | 0.117 | air |  |
| 26 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.08558643 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 7 or the table of the spaces |
| f_2 | focal length | position 2 | 1.2 | mm | 0.0048 | printed | Table 7 or the table of the spaces |
| f_3 | focal length | position 3 | 1.4 | mm | 0.0056 | printed | Table 7 or the table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- Stop: the text says that the effective stop, where the middle ray of the outer field crosses the
  axis, lies between the third and the fourth group, without a distance. The middle of the space
  is taken. It is the middle at position 1; the space changes with the zoom.
- The table was read by an AI from the text of the patent and traced before it was taken.
