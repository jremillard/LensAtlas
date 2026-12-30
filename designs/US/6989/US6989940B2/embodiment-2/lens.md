# Zoom projection lens, 1.5 times

- lens: US6989940B2/embodiment-2
- source: US6989940B2
- example: Table 4, in text.md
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
- Stop: 0.0815 behind surface 15, the middle of the space.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d12 | d15 | d18 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | inf | 0.379 | 0.012 | 0.163 | 0.36 | 2.04 | 15 |
| 2 | inf | 0.168 | 0.044 | 0.396 | 0.306 | 2.31 | 11.9 |
| 3 | inf | 0.008 | 0.088 | 0.672 | 0.145 | 2.56 | 10 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.892 | 0.109 | 1.83400 / 37.2 |  |
| 2 | infinity | 0.291 | air |  |
| 3 | -17.355 | 0.041 | 1.49700 / 81.5 |  |
| 4 | 0.724 | 0.114 | air |  |
| 5 | -1.295 | 0.038 | 1.72047 / 34.7 |  |
| 6 | 1.408 | 0.1 | air |  |
| 7 | 2.005 | 0.061 | 1.83400 / 37.2 |  |
| 8 | -15.046 | d8 | air |  |
| 9 | 2.084 | 0.107 | 1.72916 / 54.7 |  |
| 10 | -2.084 | 0.148 | air |  |
| 11 | 0.892 | 0.066 | 1.80400 / 46.6 |  |
| 12 | 3.452 | d12 | air |  |
| 13 | 0.871 | 0.123 | 1.61800 / 63.3 |  |
| 14 | -1.544 | 0.032 | 1.69895 / 30.1 |  |
| 15 | 0.529 | d15 | air |  |
| 16 | -1.593 | 0.029 | 1.56384 / 60.7 |  |
| 17 | 0.737 | 0.067 | 1.80100 / 39.5 |  |
| 18 | 5.369 | d18 | air |  |
| 19 | -0.848 | 0.035 | 1.68893 / 31.1 |  |
| 20 | 2.068 | 0.035 | air |  |
| 21 | -4.715 | 0.077 | 1.77250 / 49.6 |  |
| 22 | -0.932 | 0.004 | air |  |
| 23 | 1.43 | 0.097 | 1.80400 / 46.6 |  |
| 24 | -3.025 | 0.154 | air |  |
| 25 | 1.226 | 0.09 | 1.60311 / 60.6 |  |
| 26 | infinity | 0.117 | air |  |
| 27 | infinity | 0.549 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.08167578 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 or the table of the spaces |
| f_2 | focal length | position 2 | 1.25 | mm | 0.005 | printed | Table 4 or the table of the spaces |
| f_3 | focal length | position 3 | 1.5 | mm | 0.006 | printed | Table 4 or the table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- Stop: the text says that the effective stop, where the middle ray of the outer field crosses the
  axis, lies between the third and the fourth group, without a distance. The middle of the space
  is taken. It is the middle at position 1; the space changes with the zoom.
- The table was read by an AI from the text of the patent and traced before it was taken.
